#!/usr/bin/env bash
# Нэг долоо хоногийг бүтнээр үүсгэж шалгана:
#   JSON (gen_weekNN.py) → фонт шалгах → байрлал шалгах → урьдчилсан зураг (2 montage PNG) → PDF (xelatex).
# Ажиллуулах: scripts/build_week.sh 4 [preview_хавтас]
set -u
cd "$(dirname "$0")/.."
N=$(printf '%02d' "$1")
# Өөр курс:  COURSE=math-analysis-1b PREFIX=gen_ma1b_ scripts/build_week.sh 1
COURSE=${COURSE:-olympiad-beginner}
PREFIX=${PREFIX:-gen_}
OUT=${2:-/tmp/board-preview/$COURSE/week$N}
python3 scripts/${PREFIX}week$N.py || exit 1
npm run -s check 2>&1 | grep -E "week$N" || true
node scripts/lint-layout.mjs $COURSE/week$N
mkdir -p "$OUT"
node scripts/preview.mjs $COURSE/week$N "$OUT" >/dev/null
for i in $(seq 1 10); do convert -background white -flatten -resize 800x "$OUT/board$i.svg" "$OUT/board$i.png"; done
montage "$OUT"/board{1,2,3,4,5,6}.png -tile 2x3 -geometry +6+6 "$OUT/montage_a.png"
montage "$OUT"/board{7,8,9,10}.png -tile 2x2 -geometry +6+6 "$OUT/montage_b.png"
echo "preview: $OUT/montage_a.png $OUT/montage_b.png"
TEX=../lessons/$COURSE/week$N/lesson_plan.tex
if [ -f "$TEX" ]; then
  (cd "$(dirname "$TEX")" && xelatex -interaction=nonstopmode lesson_plan.tex >/dev/null 2>&1;
   xelatex -interaction=nonstopmode lesson_plan.tex >/dev/null 2>&1;
   echo "pdf: $(pdfinfo lesson_plan.pdf 2>/dev/null | awk '/Pages/{print $2}') хуудас, алдаа/overfull/missing: $(grep -cE '^!|Overfull|Missing character' lesson_plan.log)";
   grep -E '^!' -A2 lesson_plan.log | head -12)
fi
