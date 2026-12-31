import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { Excalidraw } from '@excalidraw/excalidraw';
import '@excalidraw/excalidraw/index.css';
import { BoardPlayer } from './engine/player.js';
import { COLORS } from './engine/plan.js';
import { Recorder, downloadBlob, downloadText, listMicrophones } from './recorder.js';
import { NOTES_W, VIEW } from './engine/view.js';
import { chaptersFilename, toChapterList, toVtt } from './chapters.js';
import { DEFAULT_BG, QUALITIES, getActiveRecording, getResume, getSettings, lessonStatus, setActiveRecording, setBoardRecorded, setSettings, setResume } from './store.js';
import { buildCues, cuesToVtt, segmentsFromChapters, subtitlesFilename } from './subtitles.js';
import { buildSearch, courseOf, readState, writeState } from './url.js';
import SettingsPanel from './SettingsPanel.jsx';
import DslPanel from './DslPanel.jsx';
import { downloadLessonSvgs, printLesson } from './export-board.js';
import { makeLesson, sceneToSteps } from './capture.js';
import { devSaveAvailable, saveLessonToRepo } from './dev-save.js';
import { setupPwa } from './pwa.js';
import { Narrator, audioUrl } from './narration.js';
import { buildUploadForm, formatDuration, uploadRecording } from './uploader.js';
import { useAuth } from './AuthContext.jsx';
import { PUBLIC_COURSE, getToken, isAuthenticated, isPublicState, ssoLoginUrl } from './auth.js';
import Home, { Weeks } from './Home.jsx';

const BG = DEFAULT_BG;
const RATES = [0.5, 0.75, 1, 1.25, 1.5, 2, 3];
// Гараар зурах горимын харандааны өнгө
const PEN_COLORS = ['black', 'blue', 'red', 'green', 'orange', 'purple'];

// URL нь төлөвийн эх сурвалж (?course=&lesson=&part=&board=) — src/url.js
const lessonFromUrl = () => readState().lesson;
const courseFromUrl = () => readState().course;
const partFromUrl = () => readState().part;
const boardFromUrl = () => readState().board;
// Самбарт бичих огноо = хичээлийг нээсэн өдөр (JSON-д хадгалсан төлөвлөгөөний огноог орлуулна)
const today = () => {
  const d = new Date();
  return `${d.getFullYear()}.${String(d.getMonth() + 1).padStart(2, '0')}.${String(d.getDate()).padStart(2, '0')}`;
};
function withTodayDate(lesson) {
  const planned = lesson.date, now = today();
  if (!planned) return { ...lesson, date: now };
  return {
    ...lesson,
    date: now,
    boards: lesson.boards.map(b => ({
      ...b,
      steps: b.steps.map(st => (typeof st.write === 'string' && st.write.includes(planned)
        ? { ...st, write: st.write.replace(planned, now) } : st)),
    })),
  };
}
// «Олимпиад анхан шат · 3-р долоо хоног · Сэдэв» → «3-р долоо хоног · Сэдэв» (хөтөлбөр дотор нэр давтахгүй)
const shortTitle = t => (t.includes(' · ') ? t.slice(t.indexOf(' · ') + 3) : t);
const fmtTime = ms => {
  const s = Math.floor(ms / 1000);
  return `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
};

// ---- эхний хуудас: хөтөлбөр сонгох → самбарын хуудас (зөвхөн тухайн хөтөлбөрийн хичээлүүд) ----
export default function App() {
  const { user, logout } = useAuth();
  const [course, setCourse] = useState(courseFromUrl());
  const [lessonSel, setLessonSel] = useState(lessonFromUrl()); // сонгосон долоо хоног (байхгүй бол жагсаалт)
  const [index, setIndex] = useState(null);
  const [courses, setCourses] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([
      fetch('/lessons/index.json', { cache: 'no-cache' }).then(r => r.json()),
      fetch('/lessons/courses.json', { cache: 'no-cache' }).then(r => (r.ok ? r.json() : [])).catch(() => []),
    ])
      .then(([list, meta]) => {
        setIndex(list);
        // courses.json-д бүртгээгүй хавтас байвал нэрийг нь хичээлийн гарчгаас авна
        const ids = [...new Set(list.map(l => courseOf(l.path)))];
        const known = meta.filter(c => ids.includes(c.id));
        const extra = ids.filter(id => !meta.some(c => c.id === id)).map(id => ({
          id, title: list.find(l => courseOf(l.path) === id).title.split(' · ')[0], description: '',
        }));
        setCourses([...known, ...extra].map(c => ({ ...c, count: list.filter(l => courseOf(l.path) === c.id).length })));
      })
      .catch(e => setError(`Хичээлийн жагсаалт ачаалагдсангүй: ${e.message}`));
  }, []);

  useEffect(() => {
    const onPop = () => { setCourse(courseFromUrl()); setLessonSel(lessonFromUrl()); };
    window.addEventListener('popstate', onPop);
    return () => window.removeEventListener('popstate', onPop);
  }, []);

  // хуудас солих: хөтөлбөр (id) → долоо хоног (path); null бол өмнөх түвшин
  const go = useCallback((id, path = null, extra = {}) => {
    // Үндсэн хуудас, долоо хоногийн жагсаалт, promo хичээл нэвтрэлтгүй; бусад хөтөлбөрийн
    // хичээлийг нээхэд MathMinds нэвтрэлт рүү явуулна.
    if (id && !isAuthenticated() && !isPublicState({ course: id, lesson: path })) {
      const target = new URL(location.href);
      target.search = buildSearch({ course: id, lesson: path, watch: readState().watch, ...extra });
      location.assign(ssoLoginUrl(target.toString()));
      return;
    }
    const url = new URL(location.href);
    url.search = buildSearch({ course: id, lesson: path, watch: readState().watch, ...extra });
    history.pushState(null, '', url);
    setCourse(id);
    setLessonSel(path);
  }, []);

  const lessons = useMemo(() => (index || []).filter(l => courseOf(l.path) === course), [index, course]);
  const meta = courses?.find(c => c.id === course);

  // AuthGate анх ачаалахад шалгадаг; энэ нь апп доторх шилжилтийг хамгаална.
  const needsLogin = !!course && !isAuthenticated() && !isPublicState({ course, lesson: lessonSel });
  useEffect(() => {
    if (needsLogin) location.replace(ssoLoginUrl(location.href));
  }, [needsLogin]);

  if (needsLogin) {
    return (
      <div className="auth-gate">
        <div className="auth-spinner" aria-hidden />
        <p>Нэвтрэх хуудас руу шилжиж байна…</p>
      </div>
    );
  }

  if (!course || (index && !lessons.length)) {
    return (
      <Home
        courses={courses}
        error={error}
        onPick={id => go(id)}
        index={index}
        resume={getResume()}
        interrupted={getActiveRecording()}
        onResume={r => go(r.course, r.lesson, { part: r.part, board: r.board })}
        onOpen={(courseId, path) => go(courseId, path)}
        user={user}
        onLogin={() => location.assign(ssoLoginUrl(location.href))}
        onLogout={logout}
      />
    );
  }
  if (!index) return null;
  if (!lessonSel || !lessons.some(l => l.path === lessonSel)) {
    return (
      <Weeks
        course={meta || { title: course }}
        lessons={lessons}
        onPick={path => go(course, path)}
        guest={!user && course !== PUBLIC_COURSE}
        onBack={() => go(null)}
        statusOf={lessonStatus}
      />
    );
  }
  return <BoardPage key={course} course={course} courseTitle={meta?.title || course} lessons={lessons} onHome={() => go(course)} />;
}

const MATHMINDS_URL = import.meta.env?.VITE_MATHMINDS_URL || 'https://mathminds.club';

function BoardPage({ course, courseTitle, lessons, onHome }) {
  const watch = useMemo(() => readState().watch, []); // сурагчийн горим: бичлэг/засвар байхгүй, гулсуурtай replay
  const [quizzes, setQuizzes] = useState({});
  const [autoNext, setAutoNext] = useState(true);
  const [api, setApi] = useState(null);
  const [lessonPath] = useState(() => {
    const p = lessonFromUrl();
    return p && lessons.some(l => l.path === p) ? p : lessons[0]?.path || null;
  });
  const [lesson, setLesson] = useState(null);
  const [error, setError] = useState('');
  const [current, setCurrent] = useState(null); // идэвхтэй самбарын id
  const [partId, setPartId] = useState(partFromUrl()); // долоо хоногийн доторх хэсэг (part)
  const [status, setStatus] = useState({ state: 'idle', progress: 0 });
  const [rate, setRate] = useState(1);
  const [uiHidden, setUiHidden] = useState(false);
  // Тэмдэглэл хуудас нээгдэхэд «танилцуулга» хэлбэрээр (самбар дээр давхарлан) харагдаж, хичээл эхлэхэд аажмаар алга болно.
  // N / 📝-ээр гараар нээвэл самбарын хажууд зай эзэлж байрлана.
  const [notesOpen, setNotesOpen] = useState(true);
  const [notesIntro, setNotesIntro] = useState(true);
  const [notesFading, setNotesFading] = useState(false);
  const toggleNotes = useCallback(() => { setNotesIntro(false); setNotesFading(false); setNotesOpen(v => !v); }, []);
  const [editMode, setEditMode] = useState(false);
  const [penColor, setPenColor] = useState('black');
  const [rec, setRec] = useState({ on: false, paused: false, elapsed: 0, level: 0, note: '', saved: '' });
  const [settings, setSettingsState] = useState(getSettings);
  const updateSettings = useCallback(patch => setSettingsState(setSettings(patch)), []);
  const [panelOpen, setPanelOpen] = useState(false);
  const [dslOpen, setDslOpen] = useState(false);
  const [mics, setMics] = useState([]);
  const [countdown, setCountdown] = useState(null);
  const [hiddenWarn, setHiddenWarn] = useState(false);
  const [exporting, setExporting] = useState('');
  const [exportMsg, setExportMsg] = useState('');
  const [pwaUpdate, setPwaUpdate] = useState(null);   // шинэ хувилбар бэлэн болсон үед
  const captureRef = useRef({ start: 0, log: [], seen: new Set() });
  const [capture, setCapture] = useState(false);
  const [auto, setAuto] = useState(false); // хичээлийг дараалан тоглуулж байна
  const [waiting, setWaiting] = useState(false); // самбар дууссан, багш дараагийнхыг эхлүүлэхийг хүлээж байна
  const autoRef = useRef(0);
  const nextRef = useRef(null); // хүлээлтийг дуусгах resolve
  const playerRef = useRef(null);
  const recRef = useRef(null);
  const wrapRef = useRef(null);
  const barRef = useRef(null);
  const boardsRef = useRef([]);        // onChange доторх хамгийн сүүлийн самбарууд
  const lessonPathRef = useRef(null);
  const lastMarkRef = useRef(null);    // сүүлд тэмдэглэсэн самбарын id
  const recordedRef = useRef(new Set()); // бичлэгт орсон самбарууд (stop() дээр хадгална)
  const countdownRef = useRef(0);      // тоолуурыг цуцлах токен
  const undoRef = useRef([]);          // ↶ буцаалтын snapshot-ууд
  const hiddenResumeRef = useRef(false);
  const pendingBoardRef = useRef(null);   // ?board=N deep link
  const takesRef = useRef({});            // самбар тус бүрийн take-ийн тоо (perBoard горим)
  const recNameRef = useRef('');          // идэвхтэй бичлэгийн файлын нэр
  const narratorRef = useRef(null);       // самбарын дуу (MP3) — src/narration.js
  const getNarrator = () => (narratorRef.current ||= new Narrator());
  const recApiRef = useRef({});           // startLesson-д recordStart/Stop (хожуу тодорхойлогдох)
  const [interrupted, setInterrupted] = useState(() => getActiveRecording()); // өмнөх бичлэг дутуу тасарсан эсэх
  const [upload, setUpload] = useState(null); // {pct, name} оруулж буй бичлэг

  // «Quiz өгөх» холбоос (quizzes.json — scripts/export_quizzes.py)
  useEffect(() => {
    fetch('/lessons/quizzes.json', { cache: 'no-cache' }).then(r => (r.ok ? r.json() : {})).then(setQuizzes).catch(() => {});
  }, []);

  // ---- хичээл ачаалах ----
  useEffect(() => {
    if (!lessonPath) return;
    // ?board=N-ийг СИНХРОНООР уншина (URL-ийн синк effect үүнийг арилгахаас өмнө)
    const wanted = boardFromUrl();
    setLesson(null);
    fetch(`/lessons/${lessonPath}.json`, { cache: 'no-cache' })
      .then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(data => {
        setLesson(withTodayDate(data));
        setCurrent(null);
        setError('');
        setPartId(p => (data.parts?.some(x => x.id === p) ? p : data.parts?.[0]?.id ?? null));
        // ?board=N (deep link / үргэлжлүүлэх) — самбар бэлэн болмогц харуулна
        pendingBoardRef.current = wanted && data.boards?.some(b => b.id === wanted) ? wanted : null;
      })
      .catch(e => setError(`«${lessonPath}» хичээл ачаалагдсангүй: ${e.message}`));
    writeState({ course, lesson: lessonPath }, { replace: true });
  }, [lessonPath, course]);

  // ---- самбарыг цонхонд багтаах ----
  const fit = useCallback(() => {
    if (!api || !wrapRef.current) return;
    const { clientWidth: W, clientHeight: H } = wrapRef.current;
    // Мобайл/нарийн дэлгэцэд тэмдэглэл нь доод overlay болдог тул баруун зай авахгүй
    const compact = typeof window !== 'undefined' && window.matchMedia?.('(max-width: 900px), (max-height: 500px)').matches;
    // тэмдэглэл (баруун) ба удирдлагын мөр (доор) самбарыг халхлахгүй — хэмжсэн өндрөөр
    const right = !uiHidden && notesOpen && !notesIntro && !compact ? NOTES_W + 30 : 0;
    const barH = barRef.current?.getBoundingClientRect().height || 56;
    const bottom = uiHidden ? 0 : barH + 20;
    // тэмдэглэл, тохиргоо, мэдэгдэл мөрний яг дээр байрлана (styles.css: --bar-h)
    wrapRef.current.parentElement?.style.setProperty('--bar-h', `${uiHidden ? 0 : Math.ceil(barH)}px`);
    const aw = Math.max(200, W - right), ah = Math.max(200, H - bottom);
    const zoom = Math.min(aw / VIEW.w, ah / VIEW.h);
    api.updateScene({
      appState: {
        zoom: { value: zoom },
        scrollX: -VIEW.x + (aw / zoom - VIEW.w) / 2,
        scrollY: -VIEW.y + (ah / zoom - VIEW.h) / 2,
      },
    });
  }, [api, uiHidden, notesOpen, notesIntro]);

  useEffect(() => {
    if (!api) return;
    playerRef.current = new BoardPlayer(api);
    playerRef.current.onChange = s => {
      setStatus(prev => ({ ...prev, ...s }));
      // самбарын дуу: зураг ЗОГСООХ (дуусаагүй) үед дуу зогсоно; түр зогсоход түр зогсоно. Зураг дуусахад дуу үргэлжилнэ.
      if (s.state === 'idle' && !s.finished && s.progress === undefined) narratorRef.current?.stop();
      else if (s.state === 'paused') narratorRef.current?.pause();
      else if (s.state === 'playing') narratorRef.current?.resume();
      // Бичиж байх үед самбар эхлэх бүрд бүлэг (chapter) тэмдэглэнэ
      if (s.progress === 0 && s.board !== undefined && recRef.current?.recording && lastMarkRef.current !== s.board) {
        lastMarkRef.current = s.board;
        recordedRef.current.add(s.board);
        const b = boardsRef.current.find(x => x.id === s.board);
        recRef.current.mark(b ? `Самбар ${b.id} — ${b.title}` : `Самбар ${s.board}`, { boardId: s.board });
      }
    };
    // e2e тестийн дэд хэрэгсэл (зөвхөн dev серверт; production build-д орохгүй)
    if (import.meta.env?.DEV) { window.__boardApi = api; window.__boardPlayer = playerRef.current; }
    return () => { playerRef.current?.stop(); narratorRef.current?.stop(); };
  }, [api]);

  useEffect(() => { boardRefSync(); });
  // PWA: шинэ хувилбар бэлэн болсон үед товч харуулна (бичиж байх үед авто-шинэчлэхгүй)
  useEffect(() => { setupPwa(update => setPwaUpdate(() => update)); }, []);
  useEffect(() => { lessonPathRef.current = lessonPath; }, [lessonPath]);
  const lessonTitleRef = useRef('');
  lessonTitleRef.current = lesson?.title ? shortTitle(lesson.title) : '';

  // Таб далд болоход Chrome анимацийг зогсоодог: анхааруулж, зураасыг түр зогсооно (дуу үргэлжилнэ)
  useEffect(() => {
    const onVis = () => {
      const hidden = document.hidden;
      setHiddenWarn(hidden && rec.on);
      if (!rec.on || !settings.autoPauseHidden) return;
      if (hidden) {
        if (playerRef.current?.state === 'playing') {
          hiddenResumeRef.current = true;
          playerRef.current.pause();
        }
      } else if (hiddenResumeRef.current) {
        hiddenResumeRef.current = false;
        playerRef.current?.resume();
      }
    };
    document.addEventListener('visibilitychange', onVis);
    return () => document.removeEventListener('visibilitychange', onVis);
  }, [rec.on, settings.autoPauseHidden]);

  useEffect(() => {
    if (!api) return;
    const ro = new ResizeObserver(() => fit());
    ro.observe(wrapRef.current);
    if (barRef.current) ro.observe(barRef.current); // мөрний өндөр өөрчлөгдөхөд дахин багтаана
    return () => ro.disconnect();
  }, [api, fit]);

  useEffect(() => { playerRef.current?.setRate(rate); }, [rate]);
  useEffect(() => { fit(); }, [fit]);

  const quizHref = quizzes[lessonPath]?.uuid ? `${MATHMINDS_URL}/quiz/${quizzes[lessonPath].uuid}/take` : null;
  const boards = lesson?.boards || [];
  const boardRefSync = useCallback(() => { boardsRef.current = boards; }, [boards]);
  const board = boards.find(b => b.id === current);
  // долоо хоногийг хэсгүүдэд (parts) хуваасан бол зөвхөн сонгосон хэсгийн самбарууд
  const parts = lesson?.parts?.length ? lesson.parts : [];
  const part = parts.find(p => p.id === partId) || parts[0] || null;
  const partBoards = useMemo(
    () => (part ? part.boards.map(id => boards.find(b => b.id === id)).filter(Boolean) : boards),
    [part, boards],
  );

  useEffect(() => {
    if (!part) return;
    writeState({ part: part.id }, { replace: true });
  }, [part]);

  // идэвхтэй самбарыг URL-д (deep link), гэхдээ хүлээгдэж буй ?board-ыг дарахгүй
  useEffect(() => {
    if (!lessonPath || pendingBoardRef.current) return;
    writeState({ board: current ?? null }, { replace: true });
  }, [current, lessonPath]);

  // үргэлжлүүлэх цэг (localStorage)
  useEffect(() => {
    if (!course || !lessonPath) return;
    setResume({ course, lesson: lessonPath, part: part?.id ?? null, board: current ?? null, at: new Date().toISOString() });
  }, [course, lessonPath, part, current]);

  const nextBoardOf = useMemo(() => {
    const i = partBoards.findIndex(b => b.id === current);
    return i >= 0 && i + 1 < partBoards.length ? partBoards[i + 1] : null;
  }, [partBoards, current]);

  // ---- самбарыг экспортлох (SVG / PDF) ----
  const exportBoards = useCallback(async mode => {
    if (!lesson) return;
    setExporting(mode);
    try {
      if (mode === 'svg') {
        await downloadLessonSvgs(lesson, settings.bg, (i, n) => setExportMsg(`SVG ${i}/${n} татагдаж байна…`));
        setExportMsg('SVG файлууд татагдав');
      } else {
        const n = await printLesson(lesson, settings.bg, courseTitle);
        setExportMsg(`${n} самбар хэвлэх цонхонд бэлэн — «PDF болгож хадгалах»-ыг сонгоно уу`);
      }
    } catch (e) {
      setExportMsg(`Экспорт алдаа: ${e.message}`);
    } finally {
      setExporting('');
    }
  }, [lesson, settings.bg, courseTitle]);

  // ---- «зурж хадгалах» (capture) горим ----
  const captureStart = useCallback(() => {
    playerRef.current?.clear();
    setCurrent(null);
    captureRef.current = { start: Date.now(), log: [], seen: new Set() };
    setEditMode(true);
    setCapture(true);
    setExportMsg('Зурж эхлээрэй — зураас бүр дарааллаараа бичигдэнэ');
  }, []);

  const captureStop = useCallback(() => {
    captureRef.current.start = 0;
    setCapture(false);
    setExportMsg('');
  }, []);

  // зурсан самбараас lesson JSON бэлтгэнэ (гарчиг/долоо хоногийг асууна)
  const captureBuild = useCallback(() => {
    const steps = sceneToSteps(api?.getSceneElements?.() || [], { timeline: captureRef.current.log });
    if (!steps.length) { setExportMsg('Зурсан зураас алга — эхлээд самбартаа зурна уу'); return null; }
    const title = window.prompt('Самбарын гарчиг', lesson?.boards?.[0]?.title || 'Самбар 1') || 'Самбар 1';
    const weekNum = Number(window.prompt('Долоо хоногийн дугаар', String(lesson?.week || 1))) || 1;
    return { weekNum, built: makeLesson({ title, week: weekNum, course, program: lesson?.program ?? null, steps }) };
  }, [api, lesson, course]);

  const captureDownload = useCallback(() => {
    const out = captureBuild();
    if (!out) return;
    downloadBlob(new Blob([JSON.stringify(out.built, null, 1)], { type: 'application/json' }),
      `lesson-${course}-week${String(out.weekNum).padStart(2, '0')}`);
    setExportMsg('JSON татагдав — public/lessons/… руу хуулж, npm run check:all-ээр шалгана');
  }, [captureBuild, course]);

  // dev сервер: шууд public/lessons/… руу бичнэ (файл байвал баталгаажуулна)
  const captureSaveRepo = useCallback(async () => {
    const out = captureBuild();
    if (!out) return;
    const req = { course, week: out.weekNum, lesson: out.built };
    try {
      let r;
      try {
        r = await saveLessonToRepo(req);
      } catch (e) {
        if (!e.exists || !window.confirm(`${course}/week${out.weekNum} аль хэдийн байна. Дарж бичих үү?`)) throw e;
        r = await saveLessonToRepo({ ...req, overwrite: true });
      }
      setExportMsg(`Хадгалагдав: ${r.path} — npm run check:all-ээр шалгана`);
    } catch (e) {
      setExportMsg(`Хадгалж чадсангүй: ${e.message}`);
    }
  }, [captureBuild, course]);

  // DSL: урьдчилан харах / хадгалах
  const dslPreview = useCallback(l => {
    setLesson(withTodayDate(l));
    setCurrent(null);
    setPartId(l.parts?.[0]?.id ?? null);
    playerRef.current?.clear();
    setExportMsg('Урьдчилан харж байна (хадгалагдаагүй) — самбарын товчоор тоглуулна');
  }, []);
  const dslDownload = useCallback(l => {
    downloadBlob(new Blob([JSON.stringify(l, null, 1)], { type: 'application/json' }), `lesson-${course}-week${String(l.week || 1).padStart(2, '0')}`);
  }, [course]);
  const dslSave = useCallback(async l => {
    const req = { course, week: l.week || 1, lesson: l };
    try {
      let r;
      try { r = await saveLessonToRepo(req); } catch (e) {
        if (!e.exists || !window.confirm(`${course}/week${req.week} аль хэдийн байна. Дарж бичих үү?`)) throw e;
        r = await saveLessonToRepo({ ...req, overwrite: true });
      }
      setExportMsg(`Хадгалагдав: ${r.path}`);
    } catch (e) { setExportMsg(`Хадгалж чадсангүй: ${e.message}`); }
  }, [course]);

  const stopAuto = useCallback(() => {
    autoRef.current++;
    setAuto(false);
    setWaiting(false);
    nextRef.current?.();
    nextRef.current = null;
  }, []);
  // хүлээж буй бол дараагийн самбарыг эхлүүлнэ (▶ / Enter / →)
  const advance = useCallback(() => {
    const r = nextRef.current;
    nextRef.current = null;
    r?.();
  }, []);

  const choosePart = useCallback(id => {
    if (id === part?.id) return;
    stopAuto();
    playerRef.current?.clear();
    setCurrent(null);
    setPartId(id);
  }, [part, stopAuto]);

  // самбарыг өөрчлөхөөс өмнө одоогийн дүрсийг хадгална (↶ буцаалт)
  const snap = useCallback(() => {
    if (!api) return;
    undoRef.current.push({ boardId: current, elements: api.getSceneElements() });
    if (undoRef.current.length > 20) undoRef.current.shift();
  }, [api, current]);

  const autoNextRef = useRef(true);
  autoNextRef.current = autoNext;
  const settingsRef = useRef(settings);
  settingsRef.current = settings;
  // «board3-take2» — самбарын дугаар + дахин бичсэн удаа
  const takeTag = useCallback(id => {
    const k = `${lessonPathRef.current}#${id}`;
    takesRef.current[k] = (takesRef.current[k] || 0) + 1;
    return `board${id}-take${takesRef.current[k]}`;
  }, []);

  // Самбарыг эхлүүлнэ: дуутай бол зургийг дууны хугацаанд (≈90%) багтааж, дууг зэрэг эхлүүлнэ.
  const beginBoard = useCallback(async (b, { timeline = false, from = 0 } = {}) => {
    const p = playerRef.current;
    const url = settingsRef.current.narration !== false && b.audio ? audioUrl(lessonPathRef.current, b.audio) : null;
    let dur = null;
    if (url) { getNarrator().stop(); dur = await getNarrator().load(url); }
    const n = dur ? getNarrator() : null;
    const opts = { fitSeconds: dur, clock: n ? () => (n.playing ? n.time : null) : null };
    // p.play/playTimeline-ийн синхрон эхлэл (stop → idle) дууссаны ДАРАА дууг эхлүүлнэ
    const run = timeline ? p.playTimeline(b, lesson, from, opts) : p.play(b, lesson, opts);
    if (dur) getNarrator().play(p.audioTime(from));
    return run;
  }, [lesson]);

  const play = useCallback(id => {
    const b = boards.find(x => x.id === id);
    if (!b || !playerRef.current) return;
    snap();
    stopAuto();
    setCurrent(id);
    setEditMode(false);
    fit();
    beginBoard(b, { timeline: watch });
  }, [boards, lesson, fit, stopAuto, snap, watch, beginBoard]);

  const show = useCallback(id => {
    const b = boards.find(x => x.id === id);
    if (!b || !playerRef.current) return;
    snap();
    stopAuto();
    setCurrent(id);
    fit();
    playerRef.current.show(b, lesson);
  }, [boards, lesson, fit, stopAuto]);

  // хүлээгдэж буй ?board=N-ийг самбар бэлэн болмогц харуулна
  useEffect(() => {
    const id = pendingBoardRef.current;
    if (id == null || !lesson || !playerRef.current || !boards.some(b => b.id === id)) return;
    pendingBoardRef.current = null;
    const owner = parts.find(pt => pt.boards.includes(id));
    if (owner) setPartId(owner.id);
    show(id);
  }, [lesson, boards, parts, show]);

  // ---- «Хичээл эхлүүлэх»: сонгосон хэсгийн эхний самбараас эхлээд долоо хоногийн бүх самбарыг дарааллаар нь
  // бичнэ (1-р хэсгийн дараа 2-р хэсэг). Самбар бүр дуусахад ⏭ / Enter / → дарахыг хүлээнэ. Esc / самбарын товч — зогсооно.
  const startLesson = useCallback(async ({ fromStart = false } = {}) => {
    if (!playerRef.current || !boards.length) return;
    const run = ++autoRef.current;
    setAuto(true);
    setEditMode(false);
    const order = parts.length
      ? parts.flatMap(p => p.boards.map(id => ({ id, partId: p.id })))
      : boards.map(b => ({ id: b.id, partId: null }));
    let i = fromStart ? 0 : Math.max(0, order.findIndex(o => o.partId === (part?.id ?? null)));
    const autoplay = !!lesson?.autoplay; // сурталчилгаа: багшгүй, бүх самбар өөрөө дараалан бичигдэнэ
    for (; i < order.length; i++) {
      if (autoRef.current !== run) return;
      const { id, partId: pid } = order[i];
      const b = boards.find(x => x.id === id);
      if (!b) continue;
      snap();
      if (pid !== null) setPartId(pid);
      setCurrent(id);
      fit();
      // «самбар тус бүр тусдаа бичлэг» горим: самбар эхлэхийн өмнө take эхлүүлнэ
      const take = settingsRef.current.perBoard && !autoplay;
      if (take && !recRef.current?.recording) await recApiRef.current.recordStart({ tag: takeTag(id), perBoardTake: true });
      const ok = await beginBoard(b, { timeline: watch });
      // автомат урсгал: сурагчийн горим (авто checkbox) эсвэл `autoplay` хичээл — багш хүлээхгүй, самбар бүрийн дараа `hold` хүлээнэ
      const hands = watch ? autoNextRef.current : autoplay;
      if (hands && ok && autoRef.current === run) {
        const hold = autoplay ? (b.hold ?? 3500) : 1500;
        const narrWait = narratorRef.current ? narratorRef.current.remainingMs() + 600 : 0; // дуу дуустал хүлээнэ
        await new Promise(r => setTimeout(r, Math.max(hold, narrWait)));
        if (autoRef.current !== run) return;
        if (i < order.length - 1) continue;
        // сүүлийн самбар: бичиж байвал автоматаар дуусгаж файл болгоно
        if (autoplay && recRef.current?.recording) await recApiRef.current.recordStop();
        break;
      }
      if (!ok || autoRef.current !== run) {
        if (take && recRef.current?.recording) await recApiRef.current.recordStop();
        return;
      }
      // дараагийн самбар автоматаар эхлэхгүй — багш тайлбараа дуусгаад ▶ / Enter / → дарна
      // (take бичиж байвал сүүлийн самбарт ч хүлээнэ: тайлбараа дуусгаад л файл хаагдана)
      if (i < order.length - 1 || (take && recRef.current?.recording)) {
        setWaiting(true);
        await new Promise(r => { nextRef.current = r; });
        setWaiting(false);
      }
      if (take && recRef.current?.recording) await recApiRef.current.recordStop();
    }
    if (autoRef.current === run) setAuto(false);
  }, [boards, parts, part, lesson, fit, snap, takeTag, watch, beginBoard]);
  const lessonAutoplayRef = useRef(false);
  lessonAutoplayRef.current = !!lesson?.autoplay;

  const step = useCallback(dir => {
    if (!partBoards.length) return;
    const i = partBoards.findIndex(b => b.id === current);
    const next = partBoards[Math.min(partBoards.length - 1, Math.max(0, (i < 0 ? -1 : i) + dir))];
    if (next) play(next.id);
  }, [partBoards, current, play]);

  // товчлуурын тоо → тухайн хэсгийн доторх дараалал (1 = хэсгийн эхний самбар)
  const boardAt = useCallback(n => partBoards[n - 1]?.id, [partBoards]);

  // ---- бичлэг ----
  const sourceRect = useCallback(() => {
    const canvas = wrapRef.current?.querySelector('canvas.excalidraw__canvas.static');
    if (!canvas || !api) return { canvas: null, rect: { x: 0, y: 0, w: 1, h: 1 } };
    const st = api.getAppState();
    const z = st.zoom.value;
    const dpr = canvas.width / canvas.clientWidth;
    return {
      canvas,
      rect: {
        x: (VIEW.x + st.scrollX) * z * dpr,
        y: (VIEW.y + st.scrollY) * z * dpr,
        w: VIEW.w * z * dpr,
        h: VIEW.h * z * dpr,
      },
    };
  }, [api]);

  const baseFileName = useCallback((tag = '') => {
    const stamp = new Date().toISOString().slice(0, 16).replace(/[:T]/g, '-');
    const partTag = part ? `-part${part.id}` : '';
    return `mathminds-${(lessonPath || 'board').replace(/\//g, '-')}${partTag}${tag ? `-${tag}` : ''}-${stamp}`;
  }, [lessonPath, part]);

  const recordStart = useCallback(async ({ tag = '', perBoardTake = false } = {}) => {
    if (recRef.current?.recording) return;
    if (!recRef.current) recRef.current = new Recorder(sourceRect, settings.bg);
    recRef.current.background = settings.bg;
    const name = baseFileName(tag);
    // 3-2-1 тоолуур — бичлэг эхлэхээс өмнө (бичлэгт орохгүй). Самбар бүрийн take-д товч (1 сек) тоолуур.
    if (settings.countdown) {
      const token = ++countdownRef.current;
      for (let n = perBoardTake ? 1 : 3; n > 0; n--) {
        if (countdownRef.current !== token) { setCountdown(null); return; }
        setCountdown(n);
        await new Promise(r => setTimeout(r, 800));
      }
      if (countdownRef.current !== token) { setCountdown(null); return; }
      setCountdown(null);
    }
    // Chromium: файлыг шууд диск рүү бичих (crash хийсэн ч хичээл үлдэнэ). Take бүрд асуухгүй.
    let fileHandle = null;
    if (window.showSaveFilePicker && !perBoardTake) {
      try {
        fileHandle = await window.showSaveFilePicker({ suggestedName: `${name}.mp4` });
      } catch { /* цуцалсан → санах ойд бичээд татна */ }
    }
    const q = QUALITIES[settings.quality] || QUALITIES['1080p'];
    // самбарын дуу (narration)-г бичлэгт шууд нэгтгэнэ — микрофонгүй ч бичигдэнэ
    const mix = settings.narration !== false ? getNarrator().mix : null;
    const res = await recRef.current.start({
      audio: settings.audioSource !== 'none', deviceId: settings.micDeviceId, fileHandle, mix,
      width: q.width, height: q.height, fps: q.fps, videoBitsPerSecond: q.videoBitsPerSecond,
    });
    recNameRef.current = name;
    lastMarkRef.current = null;
    recordedRef.current = new Set();
    // дутуу тасарсан бичлэгийг мэдэхийн тулд тэмдэглэнэ (recordStop дээр арилна)
    setActiveRecording({ lesson: lessonPath, part: part?.id ?? null, board: current ?? null, name, at: new Date().toISOString() });
    setInterrupted(null);
    setRec({
      on: true, paused: false, elapsed: 0, level: 0, saved: '',
      note: settings.audioSource === 'none' ? 'Дуугүй бичиж байна — ая дараа нэмнэ'
        : res?.mic === false ? 'Микрофонгүй бичиж байна' : '',
    });
    listMicrophones().then(setMics);
  }, [sourceRect, settings, baseFileName, lessonPath, part, current, lesson]);

  const recordStop = useCallback(async ({ discard = false } = {}) => {
    const r = recRef.current;
    if (!r?.recording) return;
    countdownRef.current++;
    setCountdown(null);
    const name = recNameRef.current || baseFileName();
    const out = await r.stop();
    narratorRef.current?.setMonitor(true);
    setActiveRecording(null);
    if (discard) {
      recordedRef.current = new Set();
      setRec(s => ({ ...s, on: false, paused: false, elapsed: 0, level: 0, note: '', saved: 'Take устгагдав' }));
      return out;
    }
    // Видеог ЭХЭЛЖ татна: Chrome нэг хуудаснаас дараалсан олон татан авалтыг («multiple downloads»)
    // хааж болдог тул хамгийн чухал файл нь эхэнд байх ёстой. Дараа нь бүлэг, субтитр.
    let saved = '';
    if (out.blob?.size) {
      downloadBlob(out.blob, name);
      saved = out.chapters?.length ? 'видео + бүлэг (vtt/txt) татагдав' : 'видео татагдав';
    } else if (out.handle) {
      saved = `${out.handle.name} руу бичигдэв${out.chapters?.length ? ' · бүлэг татагдав' : ''}`;
    }
    if (out.chapters?.length) {
      downloadText(toVtt(out.chapters), chaptersFilename(name, 'vtt'));
      downloadText(toChapterList(out.chapters), chaptersFilename(name, 'txt'));
    }
    // «Тайлбар яриа» → субтитр (самбар бүрийн хугацаанд өгүүлбэрүүдийг хуваарилна)
    let subtitles = '';
    if (settingsRef.current.subtitles && out.chapters?.length) {
      // autoplay хичээлийн notes нь багшийн тэмдэглэл тул субтитр болгохгүй — зөвхөн `subtitle`
      const byId = new Map(boardsRef.current.map(b => [b.id, lessonAutoplayRef.current ? { ...b, notes: b.subtitle || '' } : b]));
      subtitles = cuesToVtt(buildCues(segmentsFromChapters(out.chapters, out.seconds || 0, byId)));
      if (subtitles) downloadText(subtitles, subtitlesFilename(name));
    }
    if (subtitles) saved += ' · субтитр';
    // аль самбарууд бичигдсэнийг тэмдэглэнэ (долоо хоногийн жагсаалтад ✓)
    if (lessonPathRef.current) {
      for (const id of recordedRef.current) setBoardRecorded(lessonPathRef.current, id, boardsRef.current.length);
    }
    recordedRef.current = new Set();
    setRec(s => ({ ...s, on: false, paused: false, elapsed: 0, level: 0, note: '', saved }));

    // Серверт оруулах (тохируулсан бол) — ClubVideo (нийтлэгдээгүй) үүснэ
    const cfg = settingsRef.current;
    // Token талбар хоосон бол нэвтэрсэн MathMinds хэрэглэгчийн токеныг ашиглана.
    const uploadToken = cfg.uploadToken || getToken();
    const uploadReady = !!(cfg.uploadUrl && cfg.uploadClub && uploadToken);
    if (uploadReady) {
      try {
        const file = out.blob || (out.handle ? await out.handle.getFile() : null);
        if (file?.size) {
          setUpload({ pct: 0, name });
          const form = buildUploadForm({
            blob: file, fileName: `${name}.${file.type.includes('mp4') ? 'mp4' : 'webm'}`,
            club: cfg.uploadClub, title: lessonTitleRef.current || name, subtitles: subtitles || null,
            duration: formatDuration(out.seconds),
            description: `Самбар апп: ${lessonPathRef.current || ''}`,
          });
          await uploadRecording({ url: cfg.uploadUrl, token: uploadToken, form, onProgress: p => setUpload({ pct: p, name }) });
          setRec(s => ({ ...s, saved: 'Серверт оруулагдав (нийтлэгдээгүй — клубын видеонд харагдана)' }));
        }
      } catch (e) {
        setRec(s => ({ ...s, saved: `Серверт оруулж чадсангүй: ${e.message} (файл татагдсан)` }));
      } finally {
        setUpload(null);
      }
    }
    return out;
  }, [baseFileName]);
  recApiRef.current = { recordStart, recordStop };

  // Дахин бичих (take): одоогийн take-ийг устгаад (байвал) тухайн самбарыг шинээр бичнэ
  const redoBoard = useCallback(async () => {
    const id = current ?? partBoards[0]?.id;
    if (id === undefined) return;
    stopAuto();
    if (recRef.current?.recording) {
      const k = `${lessonPathRef.current}#${id}`;
      await recordStop({ discard: true });
      takesRef.current[k] = Math.max(0, (takesRef.current[k] || 1) - 1);
    }
    await recordStart({ tag: takeTag(id), perBoardTake: true });
    if (recRef.current?.recording) play(id);
  }, [current, partBoards, stopAuto, recordStop, recordStart, takeTag, play]);

  // R: perBoard горимд сонгосон самбарыг take болгон бичнэ; үгүй бол тасралтгүй бичлэг
  const toggleRecord = useCallback(async () => {
    if (recRef.current?.recording) {
      if (lessonAutoplayRef.current) { stopAuto(); playerRef.current?.stop(); } // автомат урсгалыг зогсооно
      await recordStop();
      return;
    }
    if (lessonAutoplayRef.current) {
      // сурталчилгаа: бичлэг эхэлмэгц бүх самбар эхнээс нь өөрөө дараалан бичигдэнэ, төгсөхөд бичлэг өөрөө хаагдана
      await recordStart();
      if (recRef.current?.recording) startLesson({ fromStart: true });
      return;
    }
    if (settingsRef.current.perBoard) {
      const id = current ?? partBoards[0]?.id;
      if (id === undefined) return;
      await recordStart({ tag: takeTag(id), perBoardTake: true });
      if (recRef.current?.recording) play(id);
      return;
    }
    await recordStart();
  }, [current, partBoards, recordStart, recordStop, takeTag, play, startLesson, stopAuto]);

  const recordPause = useCallback(() => {
    const r = recRef.current;
    if (!r?.recording) return;
    r.togglePause();
    setRec(s => ({ ...s, paused: r.paused }));
  }, []);

  // ---- сурагчийн горим: ▶/⏸ ба гулсуур ----
  const watchToggle = useCallback(() => {
    const p = playerRef.current;
    if (!p) return;
    if (p.state === 'playing' || p.state === 'paused') { p.toggle(); return; }
    const b = board || partBoards[0];
    if (!b) return;
    stopAuto();
    setCurrent(b.id);
    const resumeAt = p.tl?.boardId === b.id && p.time < p.tl.total - 0.05 ? p.time : 0;
    beginBoard(b, { timeline: true, from: resumeAt });
  }, [board, partBoards, lesson, stopAuto, beginBoard]);

  const scrub = useCallback(t => {
    if (!board) return;
    playerRef.current?.seek(board, lesson, t);
    const n = narratorRef.current;       // дуу зургийн хамт шилжинэ
    if (n?.audio?.src && n.started && Number.isFinite(n.audio.duration)) {
      n.audio.currentTime = Math.min(n.audio.duration, playerRef.current.audioTime(t));
    }
  }, [board, lesson]);

  // ↶ — сүүлд харуулсан самбар руу буцаана
  const undo = useCallback(() => {
    const prev = undoRef.current.pop();
    if (!prev) return;
    playerRef.current?.restore(prev.elements);
    setCurrent(prev.boardId ?? null);
  }, []);

  useEffect(() => {
    if (!rec.on) return;
    const t = setInterval(() => setRec(s => ({
      ...s, elapsed: recRef.current?.elapsed || 0, level: recRef.current?.level?.() || 0,
    })), 250);
    return () => clearInterval(t);
  }, [rec.on]);

  // ---- багшийн гар зураас (засварлах горим) ----
  useEffect(() => {
    if (!api) return;
    if (editMode) api.setActiveTool({ type: 'freedraw' });
  }, [api, editMode]);

  useEffect(() => {
    api?.updateScene({ appState: { currentItemStrokeColor: COLORS[penColor] } });
  }, [api, penColor]);

  // ---- товчлол ----
  useEffect(() => {
    const onKey = e => {
      if (e.target.closest?.('input, textarea, select, [contenteditable]')) return;
      if (editMode && e.key !== 'e' && e.key !== 'E' && e.key !== 'Escape') return;
      const digit = e.code.match(/^Digit(\d)$/)?.[1];
      if (digit && !e.ctrlKey && !e.metaKey && !e.altKey) {
        e.preventDefault();
        e.stopPropagation();
        const id = boardAt(Number(digit === '0' ? 10 : digit));
        if (id !== undefined) (e.shiftKey ? show(id) : play(id));
        return;
      }
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const k = e.key.toLowerCase();
      if (watch && ['r', 't', 'p', 'z', ',', 'e', 'c'].includes(k)) return; // багшийн хэрэгсэл — сурагчийн горимд байхгүй
      const actions = {
        ' ': () => (watch ? watchToggle() : playerRef.current?.toggle()),
        escape: () => {
          countdownRef.current++;
          setCountdown(null);
          stopAuto();
          playerRef.current?.stop();
          setEditMode(false);
        },
        enter: () => (waiting ? advance() : auto || playerRef.current?.state !== 'idle' ? (stopAuto(), playerRef.current?.stop()) : startLesson()),
        arrowright: () => (waiting ? advance() : step(1)),
        arrowleft: () => step(-1),
        r: toggleRecord,
        t: redoBoard,
        p: recordPause,
        z: undo,
        ',': () => setPanelOpen(v => !v),
        h: () => setUiHidden(v => !v),
        n: toggleNotes,
        e: () => setEditMode(v => !v),
        c: () => { playerRef.current?.clear(); setCurrent(null); },
        '+': () => setRate(r => RATES[Math.min(RATES.length - 1, RATES.indexOf(r) + 1)]),
        '=': () => setRate(r => RATES[Math.min(RATES.length - 1, RATES.indexOf(r) + 1)]),
        '-': () => setRate(r => RATES[Math.max(0, RATES.indexOf(r) - 1)]),
        // хэсэг солих
        '[': () => { const i = parts.findIndex(p => p.id === part?.id); if (i > 0) choosePart(parts[i - 1].id); },
        ']': () => { const i = parts.findIndex(p => p.id === part?.id); if (i >= 0 && i < parts.length - 1) choosePart(parts[i + 1].id); },
      };
      if (actions[k]) {
        // Excalidraw-ийн өөрийн товчлол (h — гар, e — баллуур, r — тэгш өнцөгт…) давхар ажиллахгүй
        e.preventDefault();
        e.stopPropagation();
        actions[k]();
      }
    };
    window.addEventListener('keydown', onKey, true);
    return () => window.removeEventListener('keydown', onKey, true);
  }, [play, show, step, toggleRecord, redoBoard, recordPause, undo, watch, watchToggle, editMode, boardAt, parts, part, choosePart, auto, startLesson, stopAuto, waiting, advance]);

  const initialData = useMemo(() => ({
    elements: [],
    appState: { viewBackgroundColor: BG, currentItemStrokeColor: '#1e1e1e', currentItemStrokeWidth: 2 },
  }), []);

  const playing = status.state === 'playing' || status.state === 'paused';

  // хичээл (эсвэл самбар) бичигдэж эхлэхэд танилцуулга тэмдэглэл аажмаар алга болно
  const active = playing || auto;
  useEffect(() => {
    if (!active || !notesOpen || !notesIntro) return;
    setNotesFading(true);
    setTimeout(() => { setNotesOpen(false); setNotesIntro(false); setNotesFading(false); }, 800);
  }, [active]); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <div className="app">
      <div className={`stage ${editMode ? 'editing' : ''}`} ref={wrapRef}>
        <Excalidraw
          excalidrawAPI={setApi}
          initialData={initialData}
          onChange={elements => {
            const c = captureRef.current;
            if (!capture || !c.start) return;
            for (const el of elements || []) {
              if (el?.type !== 'freedraw' || el.isDeleted || c.seen.has(el.id)) continue;
              c.seen.add(el.id);
              c.log.push({ id: el.id, t: Date.now() - c.start });
            }
          }}
          viewModeEnabled={!editMode}
          zenModeEnabled
          gridModeEnabled={false}
          langCode="en"
          UIOptions={{
            canvasActions: {
              changeViewBackgroundColor: false, clearCanvas: false, export: false,
              loadScene: false, saveToActiveFile: false, toggleTheme: false, saveAsImage: false,
            },
            tools: { image: false },
          }}
        />
        <div className="frame" aria-hidden />
      </div>

      {!uiHidden && (
        <>
          <div className="bar" ref={barRef}>
            <button className="home-btn" onClick={() => { playerRef.current?.stop(); onHome(); }} title={`${courseTitle} — долоо хоногийн жагсаалт`} aria-label="Долоо хоногууд">
              ←<span className="home-btn-text"> Долоо хоногууд</span>
            </button>
            {parts.length > 1 && (
              <div className="parts" role="tablist">
                {parts.map(p => (
                  <button
                    key={p.id}
                    role="tab"
                    aria-selected={p.id === part?.id}
                    className={`part-btn ${p.id === part?.id ? 'active' : ''}`}
                    onClick={() => choosePart(p.id)}
                    title={`${p.title} ([ / ] — хэсэг солих)`}
                  >
                    {p.title.split('·')[0].trim()}
                  </button>
                ))}
              </div>
            )}
            <div className="boards">
              {partBoards.map((b, i) => (
                <button
                  key={b.id}
                  className={`board-btn ${b.id === current ? 'active' : ''}`}
                  onClick={e => (e.shiftKey ? show(b.id) : play(b.id))}
                  title={`Самбар ${b.id} · ${i + 1}: зурах · Shift+${i + 1}: шууд харуулах`}
                >
                  <span className="num">{(i + 1) % 10}</span>{b.title}
                </button>
              ))}
            </div>
            <div className="controls">
              <button
                className={`start ${waiting ? 'next' : auto || playing ? 'on' : ''}`}
                onClick={() => (waiting ? advance() : auto || playing ? (stopAuto(), playerRef.current?.stop()) : startLesson())}
                disabled={!lesson}
                title={waiting ? 'Дараагийн самбар (Enter / →;  Esc — зогсоох)'
                  : auto || playing ? 'Зогсоох (Enter / Esc;  Space — түр зогсоох)'
                  : 'Хичээл эхлүүлэх: сонгосон хэсгээс эхлэн самбаруудыг нэг нэгээр нь бичнэ (Enter)'}
                aria-label={waiting ? 'Дараагийн самбар' : auto || playing ? 'Зогсоох' : 'Хичээл эхлүүлэх'}
              >
                {waiting ? '⏭' : auto || playing ? '⏹' : '▶'}
              </button>
              <button onClick={() => current && show(current)} disabled={!current} title="Самбарыг шууд бүтнээр харуулах (Shift+тоо)">⚡</button>
              {!watch && (
                <>
                  <button onClick={undo} title="Өмнөх дүрс рүү буцаах (Z)">↶</button>
                  <button className={editMode ? 'on' : ''} onClick={() => setEditMode(v => !v)} title="Гараар зурах горим (E)">✎</button>
                  <button className={dslOpen ? 'on' : ''} onClick={() => setDslOpen(v => !v)} title="Хичээлийг текстээр бичих (DSL)">📄</button>
                  {editMode && (capture ? (
                    <>
                      <button className="on" onClick={captureStop} title="Тэмдэглэгээг зогсоох">■</button>
                      <button onClick={captureDownload} title="Зурснаа lesson JSON болгож татах">💾 JSON</button>
                      {devSaveAvailable() && (
                        <button onClick={captureSaveRepo} title="Dev сервер: public/lessons/… руу шууд хадгалах">💾 Repo</button>
                      )}
                    </>
                  ) : (
                    <button onClick={captureStart} title="Гараар зурж, самбараа lesson JSON болгож хадгалах">⏺ Тэмдэглэх</button>
                  ))}
                  {editMode && PEN_COLORS.map(c => (
                    <button
                      key={c}
                      className={`swatch ${penColor === c ? 'on' : ''}`}
                      style={{ '--c': COLORS[c] }}
                      onClick={() => setPenColor(c)}
                      title={`Харандааны өнгө: ${c}`}
                      aria-label={c}
                    />
                  ))}
                </>
              )}
              {watch && (
                <>
                  <button onClick={watchToggle} disabled={!lesson} title="Тоглуулах / түр зогсоох (Space)">
                    {status.state === 'playing' ? '⏸' : '▶'}
                  </button>
                  <input
                    className="scrub" type="range" min="0" max={status.total || 0} step="0.05"
                    value={Math.min(status.time || 0, status.total || 0)} disabled={!board}
                    onChange={e => scrub(Number(e.target.value))}
                    aria-label="Самбарын цаг" title="Урагш / хойш шилжүүлэх"
                  />
                  <span className="scrub-time">{fmtTime((status.time || 0) * 1000)} / {fmtTime((status.total || 0) * 1000)}</span>
                  <label className="auto-next" title="Самбар дуусмагц дараагийнх автоматаар эхлэнэ">
                    <input type="checkbox" checked={autoNext} onChange={e => setAutoNext(e.target.checked)} /> авто
                  </label>
                  {quizHref && <a className="quiz-link" href={quizHref} target="_blank" rel="noreferrer">Quiz өгөх ↗</a>}
                  <a className="quiz-link" href={`${MATHMINDS_URL}/review`} target="_blank" rel="noreferrer">Давтах ↗</a>
                </>
              )}
              <select value={rate} onChange={e => setRate(Number(e.target.value))} title="Хурд (+ / −)">
                {RATES.map(r => <option key={r} value={r}>{r}×</option>)}
              </select>
              {!watch && (
                <>
              {rec.on && (
                <button className={rec.paused ? 'on' : ''} onClick={recordPause} title="Бичлэгийг түр зогсоох / үргэлжлүүлэх (P)">
                  {rec.paused ? '▶' : '⏸'}
                </button>
              )}
              <button onClick={() => redoBoard()} disabled={!lesson} title="Энэ самбарыг дахин бичих — шинэ take (T)">↻</button>
              <button className={`rec ${rec.on ? 'on' : ''}`} onClick={() => toggleRecord()}
                title="Бичлэг эхлүүлэх / зогсоох (R);  P — түр зогсоох">
                ● {rec.on ? `${fmtTime(rec.elapsed)}${rec.paused ? ' ⏸' : ''}` : 'REC'}
              </button>
              {rec.on && (
                <span className="level" title="Микрофоны түвшин"><i style={{ width: `${Math.round(rec.level * 100)}%` }} /></span>
              )}
              <button className={panelOpen ? 'on' : ''} onClick={() => setPanelOpen(v => !v)} title="Тохиргоо (,)">⚙</button>
                </>
              )}
              <button onClick={toggleNotes} className={notesOpen && !notesIntro ? 'on' : ''} title="Тайлбар яриа (N)">📝</button>
              <button onClick={() => setUiHidden(true)} title="Удирдлагыг нуух (H)">✕</button>
            </div>
            {playing && <div className="progress" style={{ width: `${Math.round((status.progress || 0) * 100)}%` }} />}
          </div>

          {notesOpen && (
            <aside
              className={`notes ${notesIntro ? 'intro' : ''} ${notesFading ? 'fading' : ''}`}
              style={{ '--notes-w': `${NOTES_W}px` }}
            >
              {part && <div className="part-title">{part.title}</div>}
              <h3>{board ? `Самбар ${board.id} — ${board.title}` : lesson?.title || 'Самбар'}</h3>
              {board?.minutes && <div className="minutes">{board.minutes} мин</div>}
              {board?.notes ? <p>{board.notes}</p> : (
                <p className="muted">
                  ▶ товч (Enter) — хичээл эхлүүлэх. Самбарын дугаар (1–9) — тухайн самбар, Shift+дугаар — шууд харуулах.
                </p>
              )}
              <details>
                <summary>Товчлол</summary>
                <ul>
                  <li><kbd>Enter</kbd> хичээл эхлүүлэх; самбар дуусахад <kbd>Enter</kbd>/<kbd>→</kbd> — дараагийн самбар</li>
                  <li><kbd>1</kbd>…<kbd>9</kbd> хэсгийн самбар зурах, <kbd>Shift</kbd>+тоо шууд харуулах</li>
                  <li><kbd>[</kbd>/<kbd>]</kbd> өмнөх / дараагийн хэсэг</li>
                  <li><kbd>←</kbd>/<kbd>→</kbd> өмнөх / дараагийн самбар</li>
                  <li><kbd>Space</kbd> түр зогсоох, <kbd>Esc</kbd> зогсоох</li>
                  <li><kbd>+</kbd>/<kbd>−</kbd> хурд, <kbd>E</kbd> гараар зурах</li>
                  <li><kbd>R</kbd> бичлэг, <kbd>T</kbd> самбарыг дахин бичих (take), <kbd>N</kbd> тэмдэглэл, <kbd>H</kbd> удирдлага нуух, <kbd>C</kbd> арчих</li>
                </ul>
              </details>
              {quizHref && !watch && (
                <div className="next-board">
                  <strong>Шалгах тест:</strong> <a href={quizHref} target="_blank" rel="noreferrer">Quiz өгөх ↗</a>
                </div>
              )}
              {nextBoardOf && (
                <div className="next-board">
                  <strong>Дараагийн самбар:</strong> {nextBoardOf.id} — {nextBoardOf.title}
                </div>
              )}
              {rec.note && <p className="warn">{rec.note}</p>}
            </aside>
          )}
        </>
      )}
      {uiHidden && (
        <button className="show-ui" onClick={() => setUiHidden(false)} title="Удирдлагыг харуулах (H)">☰</button>
      )}
      {rec.on && (
        <div className={`rec-dot ${rec.paused ? 'paused' : ''}`} title={rec.paused ? 'Бичлэг түр зогссон' : 'Бичиж байна'}>
          ● {fmtTime(rec.elapsed)}{rec.paused ? ' ⏸' : ''}
        </div>
      )}
      {countdown !== null && <div className="countdown" aria-live="polite">{countdown}</div>}
      {hiddenWarn && (
        <div className="warn-bar">
          Таб далд байна — Chrome далд табд анимацийг зогсоодог тул зураас хөлдөнө. Табыг харагдуулна уу.
        </div>
      )}
      {interrupted && !rec.on && (
        <div className="warn-bar interrupted">
          Өмнөх бичлэг дутуу тасарсан ({interrupted.lesson}{interrupted.board ? ` · самбар ${interrupted.board}` : ''}).
          {interrupted.lesson === lessonPath && interrupted.board && boards.some(b => b.id === interrupted.board) && (
            <button onClick={() => { play(interrupted.board); setActiveRecording(null); setInterrupted(null); }}>
              Самбар {interrupted.board}-ээс үргэлжлүүлэх
            </button>
          )}
          <button onClick={() => { setActiveRecording(null); setInterrupted(null); }}>Хаах</button>
        </div>
      )}
      {upload && <div className="toast">Серверт оруулж байна… {Math.round(upload.pct * 100)}%</div>}
      {rec.saved && <div className="toast">{rec.saved}</div>}
      {exportMsg && <div className="toast">{exportMsg}</div>}
      {pwaUpdate && !rec.on && (
        <button className="update-bar" onClick={() => pwaUpdate(true)}>
          Шинэ хувилбар бэлэн — шинэчлэх
        </button>
      )}
      <DslPanel
        open={dslOpen && !uiHidden && !watch}
        course={course}
        onPreview={dslPreview}
        onDownload={dslDownload}
        onSave={devSaveAvailable() ? dslSave : null}
        onClose={() => setDslOpen(false)}
      />
      <SettingsPanel
        open={panelOpen && !uiHidden}
        settings={settings}
        onChange={updateSettings}
        mics={mics}
        onRefreshMics={() => listMicrophones().then(setMics)}
        onExport={exportBoards}
        exporting={exporting}
        onClose={() => setPanelOpen(false)}
      />
      {error && <div className="error">{error}</div>}
    </div>
  );
}
