// Хичээлийг текстээр (DSL) бичиж, шууд харж, хадгалах панель. Синтакс: src/engine/dsl.js-ийн толгой.
import { useMemo, useState } from 'react';
import { compileDsl } from './engine/dsl.js';
import { lintLesson } from '../scripts/lib/lint.mjs';
import { getDslDraft, setDslDraft } from './store.js';

const SAMPLE = `title: Шинэ хичээл · 1-р долоо хоног · Сэдэв
week: 1

== 1-р хэсэг · Эхлэл
-- Нээлт | 10
notes: Тайлбар яриа энд бичнэ.
header: Гарчиг
text: Бодлого 1. Энд бодлогын нөхцөл.
text[blue,bold]: Хариу.
- жагсаалтын мөр
`;

export default function DslPanel({ open, course, onPreview, onSave, onDownload, onClose }) {
  const [text, setText] = useState(() => getDslDraft() || SAMPLE);
  const compiled = useMemo(() => (open ? compileDsl(text) : { lesson: null, errors: [] }), [open, text]);
  const warnings = useMemo(() => (compiled.lesson ? lintLesson(compiled.lesson) : []), [compiled]);
  if (!open) return null;
  const edit = v => { setText(v); setDslDraft(v); };
  return (
    <div className="panel dsl-panel" role="dialog" aria-label="Хичээл бичих (DSL)">
      <div className="panel-head">
        <strong>Хичээл бичих (DSL) · {course}</strong>
        <button className="panel-x" onClick={onClose} title="Хаах">✕</button>
      </div>
      <textarea
        className="dsl-text" value={text} spellCheck={false} onChange={e => edit(e.target.value)}
        aria-label="DSL текст"
      />
      {compiled.errors.length > 0 && (
        <ul className="dsl-errors">{compiled.errors.slice(0, 8).map(e => <li key={e}>{e}</li>)}</ul>
      )}
      {warnings.length > 0 && (
        <ul className="dsl-warnings">{warnings.slice(0, 5).map(w => <li key={w}>{w.trim()}</li>)}</ul>
      )}
      <div className="panel-actions">
        <button disabled={!compiled.lesson} onClick={() => onPreview(compiled.lesson)}>▶ Урьдчилан харах</button>
        <button disabled={!compiled.lesson} onClick={() => onDownload(compiled.lesson)}>JSON татах</button>
        {onSave && <button disabled={!compiled.lesson} onClick={() => onSave(compiled.lesson)}>💾 Repo</button>}
      </div>
      <p className="panel-hint">
        {compiled.lesson
          ? `✓ ${compiled.lesson.boards.length} самбар${warnings.length ? ` · ${warnings.length} байрлалын анхааруулга` : ''}`
          : 'Алдаа засагдтал хадгалах боломжгүй.'}
        {' '}Синтакс: <code>header:</code> <code>text[өнгө,хэмжээ]:</code> <code>- жагсаалт</code> <code>frac: a / b</code> <code>hline: x0..x1</code> <code>-- Самбар | минут</code>
      </p>
    </div>
  );
}
