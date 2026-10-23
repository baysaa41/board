import { useMemo, useState } from 'react';
import { readState, writeState } from './url.js';

// Эхний хуудас: хөтөлбөр сонгох (+ хайлт, «үргэлжлүүлэх»).
export default function Home({ courses, error, onPick, index, resume, onResume, onOpen, interrupted = null }) {
  const [q, setQ] = useState('');
  const [watch, setWatch] = useState(() => readState().watch);
  const query = q.trim().toLowerCase();

  // Хайлт: бүх хичээлийн гарчиг/сэдвээр (курс дотор хязгаарлахгүй)
  const hits = useMemo(() => {
    if (query.length < 2 || !index) return [];
    return index
      .filter(l => l.title.toLowerCase().includes(query))
      .slice(0, 40)
      .map(l => {
        const [, week = '', ...rest] = l.title.split(' · ');
        return { path: l.path, courseId: l.path.split('/')[0], week, topic: rest.join(' · ') || l.title };
      });
  }, [index, query]);

  return (
    <main className="home">
      <header>
        <h1>MathMinds Самбар</h1>
        <p>Хөтөлбөрөө сонгоно уу</p>
        <label className="home-watch" title="Бичлэг/засвар байхгүй, гулсуураар урагш хойш шилжүүлж үзэх">
          <input
            type="checkbox"
            checked={watch}
            onChange={e => { setWatch(e.target.checked); writeState({ watch: e.target.checked ? true : null }); }}
          />
          Сурагчийн горим (зөвхөн үзэх)
        </label>
        <input
          className="home-search"
          type="search"
          value={q}
          onChange={e => setQ(e.target.value)}
          placeholder="Хичээл хайх… (сэдэв, долоо хоног)"
          aria-label="Хичээл хайх"
        />
      </header>
      {error && <div className="home-error">{error}</div>}

      {query.length >= 2 ? (
        <div className="home-results">
          {hits.length === 0 && <p className="home-muted">Илэрц олдсонгүй.</p>}
          {hits.map(h => (
            <button key={h.path} className="week-card" onClick={() => onOpen?.(h.courseId, h.path)}>
              <span className="week-num">{h.week.replace('-р долоо хоног', '') || '•'}</span>
              <span className="week-text">
                <span className="week-label">{h.week || h.courseId}</span>
                <span className="week-topic">{h.topic}</span>
              </span>
            </button>
          ))}
        </div>
      ) : (
        <>
          {resume && (
            <button className="resume-card" onClick={() => onResume?.(resume)}>
              <span className="resume-title">Үргэлжлүүлэх{interrupted ? ' ⚠ бичлэг дутуу тасарсан' : ''}</span>
              <span className="resume-sub">
                {resume.lesson.split('/')[0]} · {resume.lesson.split('/')[1]}
                {resume.part ? ` · ${resume.part}-р хэсэг` : ''}
                {resume.board ? ` · Самбар ${resume.board}` : ''}
              </span>
            </button>
          )}
          {!courses && !error && <p className="home-muted">Ачаалж байна…</p>}
          <div className="course-grid">
            {courses?.map(c => (
              <button key={c.id} className="course-card" onClick={() => onPick(c.id)}>
                <span className="course-title">{c.title}</span>
                {c.description && <span className="course-desc">{c.description}</span>}
                <span className="course-count">{c.count} долоо хоногийн самбар бэлэн</span>
              </button>
            ))}
          </div>
        </>
      )}
    </main>
  );
}

// Хоёр дахь хуудас: сонгосон хөтөлбөрийн долоо хоногийн жагсаалт → самбар (+ хайлт, явцын ✓)
export function Weeks({ course, lessons, onPick, onBack, statusOf }) {
  const [q, setQ] = useState('');
  const query = q.trim().toLowerCase();
  const shown = query ? lessons.filter(l => l.title.toLowerCase().includes(query)) : lessons;

  return (
    <main className="home">
      <header>
        <button className="home-back" onClick={onBack}>← Хөтөлбөрүүд</button>
        <h1>{course?.title}</h1>
        <p>Долоо хоногоо сонгоно уу</p>
        <input
          className="home-search"
          type="search"
          value={q}
          onChange={e => setQ(e.target.value)}
          placeholder="Энэ хөтөлбөрөөс хайх…"
          aria-label="Хичээл хайх"
        />
      </header>
      {query && shown.length === 0 && <p className="home-muted">Илэрц олдсонгүй.</p>}
      <ol className="week-list">
        {shown.map(l => {
          // «Курс · 3-р долоо хоног · Сэдэв» → дугаар, сэдэв
          const [, week = '', ...rest] = l.title.split(' · ');
          const status = statusOf?.(l.path) || 'none';
          return (
            <li key={l.path}>
              <button className={`week-card ${status}`} onClick={() => onPick(l.path)}>
                <span className="week-num">{week.replace('-р долоо хоног', '')}</span>
                <span className="week-text">
                  <span className="week-label">{week}</span>
                  <span className="week-topic">{rest.join(' · ') || week}</span>
                </span>
                {status !== 'none' && (
                  <span className={`week-status ${status}`} title={status === 'done' ? 'Бүх самбар бичигдсэн' : 'Зарим самбар бичигдсэн'}>
                    {status === 'done' ? '✓' : '◐'}
                  </span>
                )}
              </button>
            </li>
          );
        })}
      </ol>
    </main>
  );
}
