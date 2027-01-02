#!/bin/bash
# Нэг хэсэг текстийг тусад нь үүсгэнэ (самбарын файлд хүрэхгүй): bash sentence.sh <хичээл> <самбар> "<текст>" [--yes [--stability 0.8 --similarity 0.9 --take 2]]
# Хоолойг manifest-ээс авна. --yes-гүй бол зөвхөн зардал. Гаралт: $BV_WORK/sent/<курс>-weekNN-<самбар>/…/week01-board1.mp3
set -eu; cd "$(dirname "$0")/../../../.."; B=$PWD; W=${BV_WORK:-${TMPDIR:-/tmp}/board-voice-$(id -u)}
D="$W/sent/${1/\//-}-$2"; mkdir -p "$D/public/lessons/s"
V=$(python3 -c 'import json,sys;p,n=sys.argv[1:];c,w=p.split("/");print(json.load(open(f"public/lessons/{c}/audio/{w}.manifest.json"))[n]["voiceId"])' "$1" "$2")
python3 -c 'import json,sys;json.dump({"title":"өгүүлбэр","boards":[{"id":1,"audioText":sys.argv[1]}]},open(sys.argv[2],"w"),ensure_ascii=False)' "$3" "$D/public/lessons/s/week01.json"
cd "$D"; if [ "${4:-}" = --yes ]; then node "$B/scripts/make-audio.mjs" s/week01 --voice "$V" --force "${@:4}"; else node "$B/scripts/make-audio.mjs" s/week01; fi
echo "$D/public/lessons/s/audio/week01-board1.mp3"
