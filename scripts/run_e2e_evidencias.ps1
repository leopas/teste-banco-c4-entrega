$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location (Join-Path $root "e2e")
if (-not (Test-Path "node_modules")) {
  npm install
}
npx playwright install chromium
npm run test:evidence
