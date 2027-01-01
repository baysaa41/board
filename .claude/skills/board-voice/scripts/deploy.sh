#!/bin/bash
# Дуутай хичээлийг сайтад гаргана: mp3 → JSON, дараа нь сайтаас татаж тулгана. Хэрэглэгч зөвшөөрсөн үед л.
. "$(dirname "$0")/lib.sh"; D=lessons/$C; mkdir -p dist/$D/audio; bad=0
F=$(for n in $N; do echo $D/audio/$K-board$n.mp3; done; ls public/$D/audio/$K.manifest.json 2>/dev/null | sed 's#^public/##')
for f in $F $D/$K.json; do cp "public/$f" "dist/$f"; done
for f in $F $D/$K.json; do curl -sf "https://board.mathminds.club/$f" | cmp -s - "public/$f" || { echo "ЗӨРСӨН $f"; bad=1; }; done
[ $bad = 0 ] && echo "сайтад таарсан: $(echo $F $D/$K.json | wc -w) файл"; exit $bad
