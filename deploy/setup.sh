#!/usr/bin/env bash
# board.mathminds.club-ийн нэг удаагийн сервер тохиргоо (root шаардлагатай):
#
#   sudo bash /var/www/board/deploy/setup.sh
#
# Юу хийнэ:
#   1. deploy/nginx-board.http.conf → /etc/nginx/sites-available/board.mathminds.club
#   2. sites-enabled-д symlink хийж, nginx -t + reload
#   3. certbot-оор board.mathminds.club-ийн Let's Encrypt сертификат авч,
#      HTTP→HTTPS redirect-ийг vhost-д нэмнэ
#   4. дахин nginx -t + reload
#
# Дараа нь шинэчлэлт хийхдээ root шаардлагагүй: deploy/deploy.sh эсвэл
# `cd /var/www/board && git pull && npm ci && npm run build` (dist/ л солигдоно).
set -euo pipefail

if [ "$(id -u)" -ne 0 ]; then
  echo "Root шаардлагатай — sudo bash deploy/setup.sh" >&2
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SITE=/etc/nginx/sites-available/board.mathminds.club

echo "→ nginx site суулгаж байна…"
cp "$SCRIPT_DIR/nginx-board.http.conf" "$SITE"
ln -sf "$SITE" /etc/nginx/sites-enabled/board.mathminds.club

echo "→ nginx -t…"
nginx -t

echo "→ nginx reload…"
systemctl reload nginx

echo "→ Let's Encrypt сертификат…"
certbot --nginx -d board.mathminds.club --redirect --non-interactive --agree-tos -m baysa@mmo.mn

echo "→ manifest MIME, HTTP/2, index no-cache (tune.sh)…"
bash "$SCRIPT_DIR/tune.sh"

echo "→ эцсийн шалгалт…"
nginx -t && systemctl reload nginx

echo
echo "✓ Бэлэн. Шалгах:"
echo "  curl -I https://board.mathminds.club/"
echo "  curl -sI https://board.mathminds.club/lessons/courses.json | grep -i cache-control"
