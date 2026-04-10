param(
  [string]$ArtifactsDir = "load-tests/artifacts",
  [string]$BusinessDate = "2026-04-09"
)

$ErrorActionPreference = "Stop"

New-Item -ItemType Directory -Path $ArtifactsDir -Force | Out-Null
New-Item -ItemType Directory -Path "$ArtifactsDir/k6" -Force | Out-Null
New-Item -ItemType Directory -Path "$ArtifactsDir/prometheus" -Force | Out-Null
New-Item -ItemType Directory -Path "$ArtifactsDir/docker-stats" -Force | Out-Null
New-Item -ItemType Directory -Path "$ArtifactsDir/logs" -Force | Out-Null

Write-Host "Subindo stack..."
docker compose up -d --build

Write-Host "Aguardando readiness basico..."
Start-Sleep -Seconds 20

$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$statsFile = "$ArtifactsDir/docker-stats/docker-stats-$timestamp.csv"

Write-Host "Iniciando coleta de docker stats..."
$statsJob = Start-Job -ScriptBlock {
  param($Path)
  docker stats --no-stream --format "{{.Name}},{{.CPUPerc}},{{.MemUsage}},{{.NetIO}},{{.BlockIO}},{{.PIDs}}" | Out-File -FilePath $Path -Append
} -ArgumentList $statsFile

Write-Host "Rodando leitura massiva (50 rps alvo)..."
k6 run "load-tests/consolidado-read.js" --env BUSINESS_DATE=$BusinessDate --summary-export "$ArtifactsDir/k6/consolidado-read-$timestamp.json"

Write-Host "Rodando escrita massiva..."
k6 run "load-tests/lancamentos-write.js" --summary-export "$ArtifactsDir/k6/lancamentos-write-$timestamp.json"

Write-Host "Rodando resiliencia (queda controlada do consolidado)..."
docker compose stop svc-consolidado
k6 run "load-tests/resilience-consolidado-down.js" --summary-export "$ArtifactsDir/k6/resilience-down-$timestamp.json"
docker compose start svc-consolidado

Write-Host "Coletando snapshot de metricas do Prometheus..."
Invoke-WebRequest -Uri "http://localhost:9090/api/v1/query?query=up" -OutFile "$ArtifactsDir/prometheus/up-$timestamp.json"
Invoke-WebRequest -Uri "http://localhost:9090/api/v1/query?query=rate(consolidado_http_requests_total[1m])" -OutFile "$ArtifactsDir/prometheus/consolidado-rps-$timestamp.json"
Invoke-WebRequest -Uri "http://localhost:9090/api/v1/query?query=histogram_quantile(0.95,sum(rate(consolidado_http_request_duration_seconds_bucket[5m])) by (le))" -OutFile "$ArtifactsDir/prometheus/consolidado-p95-$timestamp.json"

Write-Host "Coletando logs relevantes..."
docker compose logs --tail=300 svc-lancamentos > "$ArtifactsDir/logs/svc-lancamentos-$timestamp.log"
docker compose logs --tail=300 svc-consolidado > "$ArtifactsDir/logs/svc-consolidado-$timestamp.log"
docker compose logs --tail=300 rabbitmq > "$ArtifactsDir/logs/rabbitmq-$timestamp.log"

Receive-Job $statsJob | Out-Null
Remove-Job $statsJob -Force

Write-Host "Concluido. Artefatos em $ArtifactsDir"
