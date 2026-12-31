import { useMemo, useState } from 'react';
import { readState, writeState } from './url.js';
import { PUBLIC_COURSE as PROMO } from './auth.js';

// Эхний хуудас: хөтөлбөр сонгох (+ хайлт, «үргэлжлүүлэх»).
export default function Home({ courses, error, onPick, index, resume, onResume, onOpen, interrupted = null, user = null, onLogin, onLogout }) {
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

  // Сурталчилгаа: бусад хөтөлбөрөөс тусад нь, хамгийн дээр (Cup эхэнд)
  const promos = useMemo(() => (index || [])
    .filter(l => l.path.split('/')[0] === PROMO)
    .sort((a, b) => a.path.localeCompare(b.path))
    .map(l => {
      const [, kicker = '', ...rest] = l.title.split(' · ');
      return { path: l.path, kicker: kicker === 'Cup' ? 'Тэмцээн · бүртгэл нээлттэй' : `Жишээ хичээл · ${kicker}`, topic: rest.join(' · ') || l.title };
    }), [index]);

  return (
    <main className="home">
      <header>
        <div className="home-auth">
          {user ? (
            <>
              <span className="home-user" title={user.email || user.username}>
                👤 {user.first_name || user.username}
              </span>
              <button className="home-auth-btn" onClick={onLogout}>Гарах</button>
            </>
          ) : (
            <button className="home-auth-btn" onClick={onLogin}>MathMinds-ээр нэвтрэх</button>
          )}
        </div>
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
          {promos.length > 0 && (
            <section className="promo-section" aria-label="Сурталчилгаа">
              {promos.map((p, i) => (
                <button
                  key={p.path}
                  className={`promo-card${i === 0 ? ' featured' : ''}`}
                  onClick={() => onOpen?.(PROMO, p.path)}
                >
                  <span className="promo-play" aria-hidden>▶</span>
                  <span className="promo-text">
                    <span className="promo-kicker">{p.kicker}</span>
                    <span className="promo-title">{p.topic}</span>
                    {i === 0 && <span className="promo-sub">Нэвтрэхгүйгээр үзнэ · дуутай</span>}
                  </span>
                </button>
              ))}
            </section>
          )}
          {!courses && !error && <p className="home-muted">Ачаалж байна…</p>}
          {courses?.length > 0 && <h2 className="home-section">Хөтөлбөрүүд</h2>}
          <div className="course-grid">
            {courses?.filter(c => c.id !== PROMO).map(c => (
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

// «Курс · C · 2025–2026 (ММО-62) · 5–6-р анги · Сэдэв» хэлбэрийн гарчиг (олимпиадын анализ) → ангилал, он
const CAT_RE = /^[A-ZА-ЯЁӨҮ]$/u;
function parseCategory(title) {
  const [, cat = '', year = '', grades = '', ...rest] = title.split(' · ');
  const y = year.match(/\d{4}/);
  if (!CAT_RE.test(cat) || !y) return null;
  const ol = year.match(/\(([^)]+)\)/);
  return { cat, year: Number(y[0]), yearLabel: year, grades, topic: rest.join(' · '), short: ol ? ol[1].replace(/\D+/g, '') : y[0].slice(2) };
}

// Бүх хичээл ангилалтай бол ангиллаар бүлэглэж, бүлэг дотор оныг буурахаар эрэмбэлнэ; эс бөгөөс null
export function groupByCategory(lessons) {
  if (!lessons.length) return null;
  const parsed = lessons.map(l => ({ l, p: parseCategory(l.title) }));
  if (parsed.some(x => !x.p)) return null;
  const groups = new Map();
  for (const x of parsed) {
    if (!groups.has(x.p.cat)) groups.set(x.p.cat, { cat: x.p.cat, grades: x.p.grades, items: [] });
    groups.get(x.p.cat).items.push(x);
  }
  return [...groups.values()]
    .sort((a, b) => a.cat.localeCompare(b.cat))
    .map(g => ({ ...g, items: g.items.sort((a, b) => b.p.year - a.p.year || a.l.path.localeCompare(b.l.path)) }));
}

function WeekCard({ l, statusOf, onPick, num, label, topic }) {
  const status = statusOf?.(l.path) || 'none';
  return (
    <li>
      <button className={`week-card ${status}`} onClick={() => onPick(l.path)}>
        <span className="week-num">{num}</span>
        <span className="week-text">
          <span className="week-label">{label}</span>
          <span className="week-topic">{topic}</span>
        </span>
        {status !== 'none' && (
          <span className={`week-status ${status}`} title={status === 'done' ? 'Бүх самбар бичигдсэн' : 'Зарим самбар бичигдсэн'}>
            {status === 'done' ? '✓' : '◐'}
          </span>
        )}
      </button>
    </li>
  );
}

// Хоёр дахь хуудас: сонгосон хөтөлбөрийн долоо хоногийн жагсаалт → самбар (+ хайлт, явцын ✓)
export function Weeks({ course, lessons, onPick, onBack, statusOf, guest = false }) {
  const [q, setQ] = useState('');
  const query = q.trim().toLowerCase();
  const shown = query ? lessons.filter(l => l.title.toLowerCase().includes(query)) : lessons;
  const groups = groupByCategory(shown);

  return (
    <main className="home">
      <header>
        <button className="home-back" onClick={onBack}>← Хөтөлбөрүүд</button>
        <h1>{course?.title}</h1>
        <p>{groups ? 'Ангилал, он сонгоно уу' : 'Долоо хоногоо сонгоно уу'}{guest && ' · хичээлийг үзэхэд MathMinds-ээр нэвтэрнэ'}</p>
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
      {groups ? groups.map(g => (
        <section key={g.cat} className="week-group" aria-label={`${g.cat} ангилал`}>
          <h2 className="home-section week-group-title">{g.cat} ангилал <span>· {g.grades}</span></h2>
          <ol className="week-list">
            {g.items.map(({ l, p }) => (
              <WeekCard key={l.path} l={l} statusOf={statusOf} onPick={onPick} num={p.short} label={p.yearLabel} topic={p.topic || p.yearLabel} />
            ))}
          </ol>
        </section>
      )) : (
        <ol className="week-list">
          {shown.map(l => {
            // «Курс · 3-р долоо хоног · Сэдэв» → дугаар, сэдэв
            const [, week = '', ...rest] = l.title.split(' · ');
            return (
              <WeekCard key={l.path} l={l} statusOf={statusOf} onPick={onPick}
                num={week.replace('-р долоо хоног', '')} label={week} topic={rest.join(' · ') || week} />
            );
          })}
        </ol>
      )}
    </main>
  );
}
