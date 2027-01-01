#!/bin/bash
# Дууны чимээгүй завсрууд → $BV_WORK/gaps
. "$(dirname "$0")/lib.sh"; export C K BV_WORK
printf '%s\n' $N | xargs -P4 -I{} bash -c 'node scripts/audio-silence.mjs public/lessons/$C/audio/$K-board{}.mp3 0.15 > $BV_WORK/gaps/$C-$K-{}.json || echo "АЛДАА {}"'
echo "завсар: $(echo $N | wc -w) самбар → $BV_WORK/gaps"
