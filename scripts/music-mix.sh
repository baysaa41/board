#!/usr/bin/env bash
# Дуугүй бичсэн видеонд дэвсгэр ая нэмнэ. (Промо: Тохиргоо → Дуу → «Дуугүй»-гээр бичнэ.)
#
# ХЭРЭГЛЭЭ:  ./scripts/music-mix.sh <видео> <ая> [гаралт.mp4]
#   Жишээ:  ./scripts/music-mix.sh ~/promo.mp4 ~/music.mp3
#
# Ая нь видеогоос богино бол давтана; төгсгөлд нь FADE секунд fade-out хийнэ.
# Оролтын видео дуутай ч байсан түүнийг орхиж, зөвхөн аяг тавина (микрофоны шуугиан арилна).
# Тохируулах: VOLUME=0.4 FADE=5 ./scripts/music-mix.sh …
set -euo pipefail

VIDEO=${1:?ХЭРЭГЛЭЭ: $0 <видео> <ая> [гаралт.mp4]}
MUSIC=${2:?ая файлаа зааж өгнө үү}
VOLUME=${VOLUME:-0.32}   # 0.2–0.4 — доод талын текстийг дарахгүй байх
FADE=${FADE:-3}          # төгсгөлийн fade-out, секунд

for f in "$VIDEO" "$MUSIC"; do
  [ -f "$f" ] || { echo "файл олдсонгүй: $f" >&2; exit 1; }
done
command -v ffmpeg >/dev/null || { echo "ffmpeg суусан байх ёстой" >&2; exit 1; }

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO")
VCODEC=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name -of csv=p=0 "$VIDEO")
VFPS=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$VIDEO")
OUT=${3:-"${VIDEO%.*}-music.mp4"}

# fade эхлэх секунд (видео fade-ээс богино бол 0)
START=$(awk -v d="$DUR" -v f="$FADE" 'BEGIN { s = d - f; printf "%.2f", (s > 0 ? s : 0) }')

# h264-ийг дахин encode хийхгүй (хурдан, чанар алдагдахгүй); бусад кодекийг хөрвүүлнэ
if [ "$VCODEC" = "h264" ]; then
  VOPTS=(-c:v copy)
else
  # Самбарын бичлэг (canvas capture) нь VFR — `-fps_mode cfr`-гүй бол ffmpeg frame ХАЯНА
  # (~3%): эх сурвалжийн хурдаар тогтмол болгоно.
  VOPTS=(-c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -r "${VFPS:-30}" -fps_mode cfr)
fi

echo "видео ${DUR}s (${VCODEC} ${VFPS}) · ая ${VOLUME} · fade ${START}s-ээс ${FADE}s"
ffmpeg -hide_banner -loglevel error -y \
  -i "$VIDEO" -stream_loop -1 -i "$MUSIC" \
  -filter_complex "[1:a]volume=${VOLUME},afade=t=out:st=${START}:d=${FADE}[a]" \
  -map 0:v -map "[a]" "${VOPTS[@]}" -c:a aac -b:a 192k -shortest -movflags +faststart \
  "$OUT"
echo "✓ $OUT"
