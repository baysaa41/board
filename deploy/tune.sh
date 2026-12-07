#!/usr/bin/env bash
# board.mathminds.club-ийн амьд nginx тохиргоог засах (root шаардлагатай):
#
#   sudo bash /var/www/board/deploy/tune.sh
#
# certbot-ийн нэмсэн 443 блокыг хэвээр үлдээж, зөвхөн 3 зүйл нэмнэ:
#   1. manifest.webmanifest → application/manifest+json
#      (nginx-ийн mime.types-д .webmanifest байхгүй тул octet-stream болж,
#       Chrome PWA-г суулгахгүй байсан)
#   2. http2 on  (олон жижиг JS chunk-тай тул ач холбогдолтой)
#   3. index.html → no-cache (deploy дараа хуучин HTML үлдэхээс сэргийлнэ)
set -euo pipefail

if [ "$(id -u)" -ne 0 ]; then
  echo "Root шаардлагатай — sudo bash deploy/tune.sh" >&2
  exit 1
fi

SITE=/etc/nginx/sites-available/board.mathminds.club
[ -f "$SITE" ] || { echo "$SITE байхгүй — эхлээд setup.sh-ыг ажиллуулна уу" >&2; exit 1; }

python3 - "$SITE" <<'PY'
import sys
p = sys.argv[1]
s = open(p).read()
orig = s

# 1. manifest MIME
old = '    location = /manifest.webmanifest { add_header Cache-Control "no-cache"; }'
new = ('    location = /manifest.webmanifest {\n'
       '        default_type application/manifest+json;\n'
       '        add_header Cache-Control "no-cache";\n'
       '    }')
if old in s:
    s = s.replace(old, new)

# 2. HTTP/2
anchor = '    listen 443 ssl; # managed by Certbot'
if 'http2 on;' not in s and anchor in s:
    s = s.replace(anchor, anchor + '\n    http2 on;')

# 3. index.html no-cache
anchor = '    # SPA fallback'
line = '    location = /index.html       { add_header Cache-Control "no-cache"; }\n\n'
if 'location = /index.html' not in s and anchor in s:
    s = s.replace(anchor, line + anchor)

if s == orig:
    print('Өөрчлөлт шаардлагагүй (аль хэдийн зассан байна).')
else:
    open(p, 'w').write(s)
    print('Тохиргоо шинэчлэгдлээ.')
PY

nginx -t
systemctl reload nginx
echo "✓ reload хийгдлээ"
