"""public/lessons/quizzes.json үүсгэнэ: «<course>/weekNN» → {id, uuid} (WeeklyTopic.check_quiz).

Ажиллуулах (backend/ дотроос, DB-ийг зөвхөн УНШИНА):
    python3 manage.py shell < ../board/scripts/export_quizzes.py
Самбар апп хичээлийн хажууд «Quiz өгөх» холбоос харуулахад ашиглана (MathMinds /quiz/<uuid>/take).
"""
import json
from pathlib import Path

from curriculum.models import WeeklyTopic

BOARD = Path('/home/deploy/django/mathminds/board')
courses = json.loads((BOARD / 'public/lessons/courses.json').read_text())
out = {}
for c in courses:
    if not c.get('program'):
        continue
    qs = WeeklyTopic.objects.filter(program_id=c['program'], check_quiz__isnull=False).select_related('check_quiz')
    for t in qs:
        out[f"{c['id']}/week{t.week_num:02d}"] = {'id': t.check_quiz_id, 'uuid': str(t.check_quiz.uuid)}
(BOARD / 'public/lessons/quizzes.json').write_text(json.dumps(dict(sorted(out.items())), indent=1, ensure_ascii=False) + '\n')
print('quizzes.json:', len(out), 'мөр')
