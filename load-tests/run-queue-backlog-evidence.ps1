param(
  [string]$ArtifactsRoot = "evidencias-carga",
  [string]$BusinessDate = "2026-04-09",
  [int]$ConsumerDelayMs = 250,
  [string]$GrowthDuration = "180s",
  [string]$ThrottleDuration = "120s",
  [int]$ThrottlePrefetch = 50,
  [int]$DrainPrefetch = 500,
  [int]$DrainWaitSeconds = 300,
  [int]$DrainPollSeconds = 5,
  [int]$DrainTargetMessages = 50
)

$ErrorActionPreference = "Stop"

function To-UnixTs([datetime]$dt) {
  # Windows PowerShell pode retornar valores incorretos com Get-Date -UFormat %s.
  # Usar DateTimeOffset garante epoch UTC estavel.
  return [int64][DateTimeOffset]::new($dt.ToUniversalTime()).ToUnixTimeSeconds()
}

function QueryRange([string]$query, [int64]$start, [int64]$end, [string]$step, [string]$outFile) {
  $q = [System.Uri]::EscapeDataString($query)
  $uri = "http://localhost:9090/api/v1/query_range?query=$q&start=$start&end=$end&step=$step"
  Invoke-WebRequest -Uri $uri -OutFile $outFile
}

function QueryInstant([string]$query) {
  $q = [System.Uri]::EscapeDataString($query)
  $uri = "http://localhost:9090/api/v1/query?query=$q"
  for ($i = 0; $i -lt 10; $i++) {
    try {
      $raw = (Invoke-WebRequest -Uri $uri -UseBasicParsing).Content
      return ($raw | ConvertFrom-Json)
    } catch {
      Start-Sleep -Seconds 2
    }
  }
  throw "Falha ao consultar Prometheus em $uri"
}

function SumSeriesValue($promQueryResponse) {
  $sum = 0.0
  foreach ($s in $promQueryResponse.data.result) {
    $sum += [double]$s.value[1]
  }
  return $sum
}

function Get-QueueDepthSnapshot() {
  $uri = "http://localhost:15672/api/queues/%2F/lancamentos.registrados"
  $pair = "guest:guest"
  $bytes = [System.Text.Encoding]::ASCII.GetBytes($pair)
  $basicAuth = [Convert]::ToBase64String($bytes)
  $headers = @{ Authorization = "Basic $basicAuth" }

  for ($i = 0; $i -lt 10; $i++) {
    try {
      return Invoke-RestMethod -Uri $uri -Headers $headers -Method Get
    } catch {
      Start-Sleep -Seconds 2
    }
  }
  throw "Falha ao consultar RabbitMQ Management em $uri"
}

$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$base = Join-Path $ArtifactsRoot "backlog-$timestamp"
$baseUnix = ($base -replace "\\", "/")
New-Item -ItemType Directory -Path $base -Force | Out-Null
New-Item -ItemType Directory -Path (Join-Path $base "k6") -Force | Out-Null
New-Item -ItemType Directory -Path (Join-Path $base "prometheus") -Force | Out-Null
New-Item -ItemType Directory -Path (Join-Path $base "logs") -Force | Out-Null

Write-Host "Subindo stack..."
docker compose up -d --build

Write-Host "Autenticando operador para gerar eventos validos..."
$loginBody = '{"email":"operador@local","senha":"operador123"}'
$login = Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/auth/login" -ContentType "application/json" -Body $loginBody
$token = $login.access_token
if (-not $token) { throw "Falha ao obter token de autenticacao." }

Write-Host "Obtendo tipo de lancamento ativo..."
$headers = @{ Authorization = "Bearer $token" }
$tipos = Invoke-RestMethod -Method Get -Uri "http://localhost:8000/api/tipos-lancamento" -Headers $headers
$tipoId = ($tipos | Where-Object { $_.ativo -eq $true } | Select-Object -First 1).id
if (-not $tipoId) { throw "Nenhum tipo de lancamento ativo encontrado." }

$startTs = To-UnixTs (Get-Date)

Write-Host "Fase 1: parar consolidado e gerar backlog..."
docker compose stop svc-consolidado
docker run --rm -v "${PWD}:/workspace" -w /workspace/load-tests grafana/k6 run /workspace/load-tests/lancamentos-write.js --env LANCAMENTOS_BASE_URL=http://host.docker.internal:8000 --env LANCAMENTOS_TOKEN=$token --env TIPO_LANCAMENTO_ID=$tipoId --env BUSINESS_DATE=$BusinessDate --env WRITE_VUS=20 --env WRITE_DURATION=$GrowthDuration --summary-export "/workspace/$baseUnix/k6/growth.json"

$afterGrowth = To-UnixTs (Get-Date)

Write-Host "Fase 2: subir consolidado com consumo represado..."
$env:APP_CONSUMER_DELAY_MS = "$ConsumerDelayMs"
$env:APP_CONSUMER_PREFETCH = "$ThrottlePrefetch"
docker compose up -d --force-recreate svc-consolidado
docker run --rm -v "${PWD}:/workspace" -w /workspace/load-tests grafana/k6 run /workspace/load-tests/lancamentos-write.js --env LANCAMENTOS_BASE_URL=http://host.docker.internal:8000 --env LANCAMENTOS_TOKEN=$token --env TIPO_LANCAMENTO_ID=$tipoId --env BUSINESS_DATE=$BusinessDate --env WRITE_VUS=12 --env WRITE_DURATION=$ThrottleDuration --summary-export "/workspace/$baseUnix/k6/throttled.json"

Write-Host "Fase 3: remover delay e observar drenagem..."
$env:APP_CONSUMER_DELAY_MS = "0"
$env:APP_CONSUMER_PREFETCH = "$DrainPrefetch"
docker compose up -d --force-recreate svc-consolidado
Start-Sleep -Seconds 20

$pollLog = Join-Path $base "prometheus/queue-depth-poll.jsonl"
New-Item -ItemType Directory -Path (Split-Path $pollLog) -Force | Out-Null
$deadline = (Get-Date).AddSeconds($DrainWaitSeconds)
$lastTotal = $null
while ((Get-Date) -lt $deadline) {
  $snapshot = Get-QueueDepthSnapshot
  $ready = [double]$snapshot.messages_ready
  $unacked = [double]$snapshot.messages_unacknowledged
  $total = $ready + $unacked
  $lastTotal = $total

  $row = [pscustomobject]@{
    ts_unix = [int64]([DateTimeOffset]::UtcNow.ToUnixTimeSeconds())
    ready = $ready
    unacked = $unacked
    total = $total
  }
  ($row | ConvertTo-Json -Compress) | Out-File -FilePath $pollLog -Append -Encoding utf8

  if ($total -le $DrainTargetMessages) {
    Write-Host "Fila drenada abaixo do alvo: total=$total (ready=$ready unacked=$unacked)"
    break
  }

  Start-Sleep -Seconds $DrainPollSeconds
}

if ($null -ne $lastTotal -and $lastTotal -gt $DrainTargetMessages) {
  Write-Warning "Timeout aguardando drenagem: ultimo total observado=$lastTotal (alvo<=$DrainTargetMessages). Ainda assim, coletando query_range para evidencia parcial."
}

$endTs = To-UnixTs (Get-Date)

Write-Host "Coletando series temporais da fila (query_range)..."
try {
  QueryRange 'rabbitmq_queue_messages_ready{queue="lancamentos.registrados"}' $startTs $endTs "5s" (Join-Path $base "prometheus/queue-ready-range.json")
  QueryRange 'rabbitmq_queue_messages_unacked{queue="lancamentos.registrados"}' $startTs $endTs "5s" (Join-Path $base "prometheus/queue-unacked-range.json")
  QueryRange 'rabbitmq_queue_consumers{queue="lancamentos.registrados"}' $startTs $endTs "5s" (Join-Path $base "prometheus/queue-consumers-range.json")
  QueryRange 'rabbitmq_queue_messages_ready' $startTs $endTs "5s" (Join-Path $base "prometheus/queue-ready-all-range.json")
  QueryRange 'rabbitmq_queue_messages_unacked' $startTs $endTs "5s" (Join-Path $base "prometheus/queue-unacked-all-range.json")
  QueryRange 'rate(rabbitmq_queue_messages_published_total{queue="lancamentos.registrados"}[1m])' $startTs $endTs "5s" (Join-Path $base "prometheus/queue-published-rate-range.json")
  QueryRange 'rate(rabbitmq_queue_messages_acked_total{queue="lancamentos.registrados"}[1m])' $startTs $endTs "5s" (Join-Path $base "prometheus/queue-acked-rate-range.json")
} catch {
  Write-Warning "Coleta via Prometheus falhou nesta rodada; mantendo evidencias da API de management."
}

docker compose logs --tail=400 rabbitmq > (Join-Path $base "logs/rabbitmq.log")
docker compose logs --tail=400 svc-consolidado > (Join-Path $base "logs/svc-consolidado.log")
docker compose logs --tail=400 svc-lancamentos > (Join-Path $base "logs/svc-lancamentos.log")

@{
  run_dir = $base
  start_ts = $startTs
  after_growth_ts = $afterGrowth
  end_ts = $endTs
  consumer_delay_ms = $ConsumerDelayMs
  tipo_lancamento_id = $tipoId
  throttle_duration = $ThrottleDuration
  throttle_prefetch = $ThrottlePrefetch
  drain_prefetch = $DrainPrefetch
  drain_wait_seconds = $DrainWaitSeconds
  drain_poll_seconds = $DrainPollSeconds
  drain_target_messages = $DrainTargetMessages
  last_queue_total_observed = $lastTotal
} | ConvertTo-Json | Out-File (Join-Path $base "run-metadata.json")

Write-Host "Evidencias geradas em $base"
