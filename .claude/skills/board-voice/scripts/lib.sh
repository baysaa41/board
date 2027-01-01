# sh скриптүүдийн нийтлэг хэсэг: $P хичээл, $N самбарууд, $BV_WORK
cd "$(dirname "${BASH_SOURCE[0]}")/../../../.."; set -u
export BV_WORK=${BV_WORK:-${TMPDIR:-/tmp}/board-voice-$(id -u)}; mkdir -p "$BV_WORK"/{gaps,gapsold,oldmp3,pcm,sync}
P=${1:?хичээл: курс/weekNN}; shift; C=${P%/*}; K=${P##*/}
N=${*:-$(python3 -c "import json,sys;print(*[b['id'] for b in json.load(open(f'public/lessons/{sys.argv[1]}.json'))['boards'] if b.get('audio')])" "$P")}
