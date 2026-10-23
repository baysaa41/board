#!/usr/bin/env bash
# board/ → статик build → серверт rsync. ХЭРЭГЛЭЭ: DEPLOY_TARGET=user@host:/var/www/board ./deploy/deploy.sh
# Дараах бүх шалгалт ногоон биш бол build/илгээлт хийхгүй.
set -euo pipefail
cd "$(dirname "$0")/.."
: "${DEPLOY_TARGET:?DEPLOY_TARGET=user@host:/var/www/board гэж зааж өгнө үү}"
npm run test:run
npm run check:all
npm run check:determinism
npm run build
# dist/ → зорилтот сервер (sw.js, index.html-ийг сүүлд — шинэ assets бэлэн болсны дараа)
rsync -az --delete --exclude 'sw.js' --exclude 'index.html' dist/ "$DEPLOY_TARGET/dist/"
rsync -az dist/sw.js dist/index.html dist/manifest.webmanifest "$DEPLOY_TARGET/dist/"
echo "✓ deploy дууслаа → $DEPLOY_TARGET"
