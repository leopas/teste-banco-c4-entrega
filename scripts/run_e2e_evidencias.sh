#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/e2e"
if [[ ! -d node_modules ]]; then
  npm install
fi
npx playwright install chromium
npm run test:evidence
