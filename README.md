# MathMinds Самбар (`board.mathminds.club`)

Хичээлийг гар бичмэл харандааны зураасаар самбарт «бичиж» заах, дуутай видео бичлэг хийх
бие даасан апп. MathMinds-ийн үндсэн кодоос тусдаа (Vite + React + `@excalidraw/excalidraw`).

## Ажиллуулах

```bash
cd board
npm install
npm run dev        # http://127.0.0.1:5174, дотоод сүлжээнд http://<энэ машины IP>:5174 (host 0.0.0.0)
npm run dev:https  # HTTPS (өөрөө гарын үсэг зурсан cert) — LAN-аас микрофонтой бичихэд шаардлагатай
npm run build      # dist/ — статик файлууд (PWA: sw.js + manifest.webmanifest)
npm run preview    # build-ийг локалаар үзэх

npm test           # vitest (watch)
npm run test:run   # нэг удаа (108 тест)
npm run e2e        # бодит headless Chrome дээр e2e (бичлэг, replay, upload, dev-save) — 8 тест
npm run check:determinism  # 102 хичээлийн planBoard гаралтын хэш (engine өөрчлөлтийн хамгаалалт)
npm run ci         # test + check:all + check:determinism + build
npm run check      # бүх хичээлийн глиф + давхар id (build_week.sh үүнийг ашиглана)
npm run check:all  # schema + глиф + байрлал, БҮХ 102 хичээлээр (гол шалгалт)
npm run glyph-report        # фонтын хамрах хүрээ: GLYPHS vs браузерын fallback (--json)
node scripts/preview.mjs olympiad-beginner/week01 preview   # самбаруудыг SVG болгож харах
```

## Нэвтрэлт (MathMinds SSO) — 2026-10-23

- Бүх хөтөлбөр MathMinds-ийн нэвтрэлт шаардана; зөвхөн **Сурталчилгаа** (`promo`) хөтөлбөр нээлттэй.
- Урсгал: board → `https://mathminds.club/board-sso?return=<board URL>` → (нэвтрээгүй бол login) →
  one-time код `#sso=…` → `POST /users/api/board-sso/exchange/` → MathMinds JWT.
- Токен `localStorage`-ийн `board:auth` (access, refresh, user). `src/auth.js` нь Bearer header,
  401 үед refresh хийнэ. `src/AuthGate.jsx` бүх аппыг хамгаална.
- «Гарах» → `https://mathminds.club/board-logout` — MathMinds-ийн session-ыг ч устгана
  (эсрэг тохиолдолд SSO шууд дахин нэвтрүүлнэ).
- Env: `VITE_MATHMINDS_URL` (анхдагч `https://mathminds.club`), `VITE_API_BASE_URL`
  (анхдагч `https://api.mathminds.club`). Dev утгууд `.env.development`-д.
- Backend: `users/api/board-sso/code/` (IsAuthenticated) ба `board-sso/exchange/`
  (AllowAny, 120 секундын one-time code, Redis). CORS-д `https://board.mathminds.club` нэмэгдсэн.

## Ашиглах (багш)

Урсгал: **хөтөлбөр** сонгох (`public/lessons/courses.json`) → тухайн хөтөлбөрийн **долоо хоногийн жагсаалт**аас сонгох →
**самбар** (зөвхөн тэр хөтөлбөрийн хичээлүүд). `← Долоо хоногууд` / `← Хөтөлбөрүүд` товч болон браузерын «буцах» ажиллана.
URL: `?course=…` (жагсаалт), `?course=…&lesson=…&part=…` (самбар).
Самбарын хуудас нээгдэхэд баруун талд хэсэг/долоо хоногийн нэр, товчлол бүхий тэмдэглэл харагдаж, хичээл эхлэхэд аажмаар алга болно (бичлэгт орохгүй; `N`/📝 — дахин нээх). Долоо хоног солихдоо `← Долоо хоногууд`.
Самбарт бичигдэх **огноо нь хичээлийг нээсэн өдөр** (JSON-ийн `date` болон тэр огноотой `write` текстийг ачаалахдаа өнөөдрөөр солино — `App.jsx` → `withTodayDate`).

| Товч | Үйлдэл |
|---|---|
| `[` / `]` (эсвэл таб) | долоо хоногийн доторх өмнөх / дараагийн хэсэг |
| `Enter` (эсвэл ногоон `▶` товч) | хичээл эхлүүлэх: сонгосон хэсгийн эхний самбараас бичнэ; самбар дуусахад товч цэнхэр `⏭` болж багшийг хүлээнэ — `Enter` / `→` / `⏭` дарахад дараагийн самбар (1-р хэсгийн дараа 2-р хэсэг); `Esc` — зогсоох |
| `1`…`9` (эсвэл доорх товч) | сонгосон хэсгийн N-р самбарыг арчаад гараар бичиж эхэлнэ |
| `Shift`+`1`…`9` (эсвэл Shift+дарах, ⚡) | самбарыг **шууд** бүтнээр харуулна |
| `←` / `→` | өмнөх / дараагийн самбар |
| `Space` | түр зогсоох / үргэлжлүүлэх |
| `Esc` | зогсоох |
| `P` | бичлэгийг түр зогсоох / үргэлжлүүлэх |
| `Z` | өмнөх дүрс рүү буцаах (↶) |
| `,` | тохиргооны панель (чанар, микрофон, дэвсгэр, экспорт) |
| `+` / `−` | хурд (0.5× … 3×) |
| `E` | гараар зурах горим (багш өөрөө нэмж зурах) |
| `R` | бичлэг эхлүүлэх / зогсоох → видео файл татагдана |
| `N` | «Тайлбар яриа» тэмдэглэл харуулах / нуух |
| `H` | удирдлагыг бүхэлд нь нуух |
| `C` | самбарыг арчих |

- **Бичлэг** нь зөвхөн самбарын 16:9 хэсгийг (1920×1080, 30fps) + микрофоныг бичнэ. Удирдлагын
  мөр, тэмдэглэл, браузерын tab бичлэгт **орохгүй**. OBS шаардлагагүй. Chrome-д MP4, боломжгүй
  бол WebM.
- Бичлэг хийх үед tab **харагдаж** байх ёстой (далд tab-д Chrome анимацийг зогсоодог).
- Нэг самбар үргэлж яг ижил харагдана (гар чичрэлт seed-тэй), тиймээс «шууд харуулах» нь
  зурсантай адилхан гарна.

## Бичлэг (2026-10-03-нд шинэчлэгдсэн)

- **3-2-1 тоолуур** (тохиргоогоор унтрааж болно) — бичлэгт орохгүй.
- **Түр зогсоох/үргэлжлүүлэх** (`P` эсвэл ⏸) — зогссон хугацаа видеонд орохгүй, `elapsed`
  зөв тооцогдоно (бүлэг тэмдэглэгээ ч pause-ыг хасаж бичнэ).
- **Дуу**: **Микрофон** эсвэл **Дуугүй** (тохиргооны панельд). Дуугүй горимд аудио track
  огт нэмэгдэхгүй, `getUserMedia` дуудагдахгүй — дэвсгэр аяг дараа нь доорх
  `scripts/music-mix.sh`-ээр нэмнэ.
- **Микрофон сонгох** + **түвшний индикатор** (тохиргооны панельд).
- **Чанар**: 720p/1080p/1080p60 (3/6/12 Mbps) — `src/store.js` → `QUALITIES`.
- **Далд таб**: Chrome далд табд анимацийг зогсоодог тул анхааруулга гарч, зураас автоматаар
  түр зогсоно (дуу үргэлжилнэ). Таб харагдмагц зураас үргэлжилнэ.
- **Crash-аас хамгаалалт**: Chrome дээр `showSaveFilePicker`-ээр chunk-уудыг **шууд диск рүү**
  бичнэ (хөтөч унасан ч файл үлдэнэ). Бусад хөтөнд санах ойд бичээд татна.
- **Бүлэг (chapter)**: самбар эхлэх бүрд цагийг тэмдэглэж, видеотой хамт
  `<нэр>-chapters.vtt` ба `-chapters.txt` татна (YouTube-д chapter/субтитр болгож хийчихнэ).
- Таб **харагдаж** байх ёстой; микрофон зөвхөн HTTPS эсвэл localhost дээр ажиллана.

## Самбарыг зурж хадгалах (capture)

`✎` (гараар зурах) горимд **⏺ Тэмдэглэх** дараад самбараа зурна — зураас бүр цагтай нь
бүртгэгдэнэ. Дараа нь **💾 JSON** нь `sceneToSteps()`-ээр `stroke` алхмуудтай lesson JSON
үүсгэж татна (урт завсар нь `pause` болно, хамгийн ихдээ 3 сек). Гарсан файлыг
`public/lessons/<course>/weekNN.json` руу хуулж, `npm run check:all`-ээр шалгана.
(Dev сервер дээр шууд бичих `POST /__save-lesson` endpoint төлөвлөгдсөн — одоогоор идэвхгүй;
толгойн `src/dev-save.js` бэлэн.)

## Экспорт

Тохиргооны панель (`,`) → **SVG татах** (самббар бүр тусдаа файл) эсвэл
**Бүх самбар → PDF** (хэвлэх цонх нээгдэж, «PDF болгож хадгалах»-ыг сонгоно; A4 landscape).
Экспорт нь `buildBoardElements()`-ээр ижил дүрс үүсгэдэг тул самбар дээрхтэй яг адил.

## Төлөв хадгалалт (localStorage)

`src/store.js` (бүх хандалт try/catch-тай, `board:` prefix):

| Түлхүүр | Агуулга |
|---|---|
| `board:settings` | чанар, микрофон, дэвсгэр өнгө, тоолуур, далд табын автомат зогсолт |
| `board:resume` | сүүлийн хичээл/хэсэг/самбар — эхний хуудсанд «Үргэлжлүүлэх» карт |
| `board:progress:<path>` | аль самбар бичигдсэн (долоо хоногийн жагсаалтад ✓ / ◐) |

URL нь мөн төлөв: `?course=…&lesson=…&part=…&board=…` — deep link, back/forward, дахин ачаалахад хадгалагдана.

## PWA ба HTTPS

- `vite-plugin-pwa` нь **app shell**-ийг кэшилнэ; **хичээлүүд кэшлэгдэхгүй** (`globIgnores`),
  харин `/lessons/**` нь **NetworkFirst** runtime кэштэй (офлайн үед сүүлийн хувилбар).
  Тиймээс deploy хийсний дараа шинэ агуулга шууд харагдана.
- Шинэ хувилбар бэлэн болоход «Шинэ хувилбар бэлэн — шинэчлэх» товч гарна.
  **Бичиж байх үед авто-шинэчлэлт хийгдэхгүй** (`registerType: 'prompt'`).
- LAN-аас (таблет/утас) микрофонтой бичихэд HTTPS шаардлагатай: `npm run dev:https`
  (өөрөө гарын үсэг зурсан cert — хөтөч нэг удаа «үргэлжлүүлэх» гэж асууна) эсвэл mkcert.
- Хэрэв SW муудвал консолоос `unregisterPwa()` (`src/pwa.js`) дуудаж цэвэрлэнэ.

## Хичээл нэмэх

1. `public/lessons/<курс>/<долоо хоног>.json` үүсгэнэ.
2. `public/lessons/index.json`-д `{ "path": "...", "title": "..." }` нэмнэ (`lessonlib.save()` автоматаар нэмдэг).
   Шинэ курс бол `public/lessons/courses.json`-д `{ "id": "<курс>", "title": "…", "description": "…" }` нэмнэ.
3. `npm run check` болон `node scripts/preview.mjs <path> preview`-ээр шалгана.

Rebuild хийх шаардлагагүй. JSON нь ажиллах үедээ уншигддаг.

### JSON формат

```jsonc
{
  "title": "…", "date": "2026.09.30",
  "parts": [                                          // долоо хоногийг хэсгүүдэд хуваах (заавал биш)
    { "id": 1, "title": "1-р хэсэг · …", "boards": [1, 2, 3] },
    { "id": 2, "title": "2-р хэсэг · …", "boards": [4, 5] }
  ],
  "boards": [
    {
      "id": 1, "title": "Нээлт", "minutes": 10,
      "speed": 900, "gap": 47, "maxStrokeSeconds": 8, // заавал биш: самбарын хурд/завсар/урт зураасны дээд хугацаа
      "notes": "Багшийн тайлбар яриа (зөвхөн багшид харагдана, бичлэгт орохгүй)",
      "steps": [
        { "header": "Гарчиг" },                       // огноо + улбар шар гарчиг + доогуур зураас
        { "pen": "black", "width": "medium" },         // өнгө: black/red/green/blue/orange/purple/gray, зузаан: thin/medium/bold
        { "write": "текст", "at": [x, y], "size": 18, "underline": true, "boxed": true },
        { "lines": ["мөр 1", "мөр 2"], "at": [x, y], "size": 16, "lh": 42 },
        { "box": [x0, y0, x1, y1] }, { "ellipse": [cx, cy, rx, ry] },
        { "arrow": [x0, y0, x1, y1] }, { "line": [[x, y], [x, y]] },
        { "vline": [x, y0, y1] }, { "hline": [x0, x1, y] },
        { "dot": [x, y] }, { "dots": [[x, y], [x, y]] }, { "rabbit": [cx, cy, r] },
        { "grid": { "at": [x, y], "cols": 4, "rows": 3, "cell": [100, 80], "labels": ["1", "2"] } },
        { "stroke": { "points": [[x, y], [x, y]], "color": "red", "width": "bold" } },  // гараар зурсан зураас
        { "pause": 800 }                                // мс
      ]
    }
  ]
}
```

- `version` (1) — lesson schema хувилбар; байхгүй бол v1. `npm run check:all` бүх хичээлийг
  schema, давхар id, глиф, байрлалаар шалгана; `npm run glyph-report` фонтын хамрах хүрээг харуулна.
- `stroke` алхам нь гараар зурсан зураасыг (capture горим) шууд оруулна: `points` нь scene
  координат, `color`/`width` нь заавал биш. `pen` төлөвийг өөрчлөхгүй, санамсаргүй байдлыг хөндөхгүй.
- Координат: самбарын бичлэгийн хүрээ нь `x 250–1850`, `y 60–960` (`src/engine/view.js` → `VIEW`).
  Гарчиг ихэвчлэн `x = 360`, огноо баруун дээд буланд.
- `write`/`lines` дахь `at` нь **суурь шугам**; `size` = жижиг үсгийн өндөр (px). Нэг тэмдэгт ≈ `size` px өргөн.
- Шинэ тэмдэгт хэрэгтэй бол `src/engine/font.js` → `GLYPHS`-д нэмнэ (нэгж: x-өндөр = 1, том үсэг 1.5, y дээшээ).
  Нэмээгүй тэмдэгтийг браузер **гараар зурна** (`src/engine/fallback.js`: системийн фонтоор canvas-д зурж,
  араг ясыг нь зураас болгоно). `npm run check` ийм тэмдэгтийг анхааруулга болгон харуулна; `preview.mjs`
  (Node) тэднийг зурж чадахгүй тул цоорхой үлдэнэ.
- `parts` байхгүй бол бүх самбар нэг жагсаалтад харагдана.

## Бүтэц

```
src/
  engine/font.js          гар бичмэлийн кирилл фонт (нэг зураасан глиф)
  engine/fallback.js      фонтод байхгүй тэмдэгтийг системийн фонтоос араг яс болгож зурна
  engine/plan.js          JSON алхам → зураасны жагсаалт (seed-тэй «гар чичрэлт»)
  engine/elements.js      freedraw элемент үүсгэх цэвэр функц (resample, buildBoardElements, strokeSpeed)
  engine/player.js        зураасыг updateScene()-ээр хөдөлгөөнтэй зурна (хурд/завсар, буцаалт)
  engine/lesson-schema.js lesson JSON-ийн schema шалгалт (SCHEMA_VERSION = 1)
  engine/view.js          VIEW / FRAME / NOTES_W — нэг эх сурвалж (React-гүй, Node ч импортолно)
  recorder.js             самбарын 16:9 + микрофон → MediaRecorder (pause, чанар, диск рүү бичих)
  chapters.js             бүлэг/цагийн тэмдэглэгээ → .vtt ба жагсаалт (цэвэр)
  capture.js              гараар зурсан элемент → lesson JSON алхам (цэвэр)
  export-board.js         SVG татах, бүх самбарыг PDF болгож хэвлэх
  store.js                localStorage төлөв (тохиргоо, үргэлжлүүлэх, явц)
  url.js                  URL query төлөв (?course/lesson/part/board)
  pwa.js                  service worker бүртгэл ба шинэчлэлтийн мэдэгдэл
  dev-save.js             dev-only «public/lessons руу хадгалах» клиент (endpoint идэвхгүй)
  SettingsPanel.jsx       тохиргооны панель
  Home.jsx / App.jsx      хуудсууд, самбар, удирдлага, товчлол
  test/setup.js           vitest + jsdom тохиргоо
public/lessons/      хичээлийн JSON
scripts/             check-lessons.mjs, check-all.mjs, glyph-report.mjs, preview.mjs,
                     lint-layout.mjs, lib/lint.mjs, build_week.sh, music-mix.sh, gen_*_weekNN.py
```

## Production (`board.mathminds.club`)

Статик сайт тул backend шаардлагагүй.

1. DNS: `board.mathminds.club` → production серверийн IP (A record).
2. Сервер дээр: `git pull && npm ci && npm run build` → `dist/`.
3. nginx:

```nginx
server {
    listen 80;
    server_name board.mathminds.club;
    root /home/deploy/django/mathminds/board/dist;
    index index.html;

    location /lessons/ { add_header Cache-Control "no-cache"; try_files $uri =404; }
    location /assets/  { add_header Cache-Control "public, max-age=31536000, immutable"; }
    location /         { try_files $uri /index.html; }
}
```

4. TLS: `sudo certbot --nginx -d board.mathminds.club`.

Микрофон (`getUserMedia`) зөвхөн HTTPS эсвэл localhost дээр ажиллана.


## 2026-10-03 (2): шинэ боломжууд

### Бичлэг
- **Субтитр** — «Тайлбар яриа» (`board.notes`) нь самбар бүрийн бичлэгийн хугацаанд өгүүлбэр тус бүрийн урттай
  жигнэж хуваарилагдан `<нэр>-subtitles.vtt` болж татагдана (бодит яриаг таньдаггүй тул ойролцоо; засаж болно). Тохиргоогоор унтрааж болно.
- **Самбар тус бүрийн take** (тохиргоо: «Самбар бүрийг тусдаа файл»): `R` — сонгосон самбарыг бичлэг эхлүүлээд
  тоглуулна; «Хичээл эхлүүлэх» горимд самбар бүрд take автоматаар эхэлж, багш `Enter`/`→` дарахад хаагдан файл болно
  (`…-board3-take1-….mp4`). `T` / `↻` — **дахин бичих**: идэвхтэй take-г УСТГАЖ ижил дугаараар шинээр эхлүүлнэ;
  аль хэдийн хадгалагдсан бол дараагийн take (`take2`) болно.
- **Дутуу тасарсан бичлэг**: бичлэг эхлэхэд `board:recording` тэмдэг тавигдаж, зөв зогсоход арилна. Таб унасан/хаагдсан
  бол дараагийн нээлтэд анхааруулга + «Самбар N-ээс үргэлжлүүлэх» товч гарна (эхний хуудасны «Үргэлжлүүлэх» картад ч).
- **Серверт оруулах** (тохиргоо ⚙ → «Серверт оруулах»): бичлэг дууссаны дараа `POST /api/club-videos/upload-recording/`
  (backend `clubs/views.py` → `board_upload.py`: mp4/webm ≤ 2 GB, `.vtt`, S3) руу multipart-аар явна → **нийтлэгдээгүй**
  `ClubVideo` үүснэ. Зөвхөн клубын багш/админ. URL + JWT access token + клубын ID-г тохиргоонд (localStorage) хадгална;
  token нь 1 хоногийн настай. nginx-д `client_max_body_size` хангалттай (≥ 2g) байх ёстой.

### Самбар зурж хадгалах / DSL
- **Dev-save**: capture горимд `💾 Repo` (зөвхөн `npm run dev`) — `POST /__save-lesson` нь schema шалгаж, `public/lessons/<course>/weekNN.json`
  руу атомаар бичиж `index.json`-д бүртгэнэ. Файл байвал асууж баталгаажуулна; зөвхөн ижил origin; path traversal хориотой.
  Production build-д энэ endpoint **байхгүй** (`apply: 'serve'`).
- **DSL** (Python-гүй хичээл бичих): самбарын `✎` горимд `📄` товч → текст засварлагч (синтакс алдаа/байрлалын анхааруулга шууд),
  «Урьдчилан харах», `💾 Repo`, `JSON татах`. CLI: `node scripts/dsl-build.mjs examples/dsl-example.lesson.txt --course demo --week 1 --overwrite`.
  Синтакс: `src/engine/dsl.js`-ийн толгой (`header:`, `text[өнгө,хэмжээ,underline,boxed]:`, `- жагсаалт`, `frac: a / b`, `hline: x0..x1`,
  `box:`, `arrow:`, `gap:`, `at:`, `json: {…түүхий алхам}`; мөр автоматаар доош явж, урт мөр шилжинэ).

### Сурагчийн горим (replay)
`?watch=1` (эсвэл эхний хуудасны «Сурагчийн горим» checkbox): бичлэг/засвар/тохиргоо байхгүй; **гулсуур**-аар самбарыг урагш/хойш
шилжүүлнэ (`engine/timeline.js` — `player.js`-тэй ижил хурд/seed тул дүрс яг ижил), ▶/⏸, хурд, «авто» (самбар дуусмагц дараагийнх).
**Quiz өгөх ↗** нь `public/lessons/quizzes.json`-оос (`python3 manage.py shell < ../board/scripts/export_quizzes.py` — DB-ээс УНШИНА;
`WeeklyTopic.check_quiz`) MathMinds `/quiz/<uuid>/take` руу; **Давтах ↗** нь `/review` руу. `VITE_MATHMINDS_URL`-ээр домэйныг солино.
> Хязгаарлалт: самбарын томьёог SM-2 `ProblemReview` руу АВТОМАТААР нэмэхгүй — энэ апп өөр origin (MathMinds-ийн нэвтрэлтгүй),
> хичээлийн самбарууд `Problem` id-тай холбогдоогүй. Одоо зөвхөн холбоос.

### Чанарын хяналт
- **Lint** (`scripts/lib/lint.mjs`): хүснэгтийн нүдний өргөн **ба өндөр**, хүснэгтийн шугам/`hline`/`arrow` бодит сегментээр текст дайрахыг
  (диагональ ч) шалгана. `line` (график, зураас дарах) ба `ellipse` (дугуйлах) зориудаар текст дайрдаг тул орохгүй. Давхар язгуурын
  дээд зураас (`2.3·size`) дээд мөртэй мөргөлдөхийг текст-текстийн давхцал барина (тестэй).
- **Фонт**: грек жижиг/том үсгийн дутууг, латин `J`, `∮ ⊗ ⊕ ∂ ∇ ∏ ⊃ ⊇ ¬ ∧ ∨ ↦ ÷ ∓ … ∘ ∼` ба ишлэлийн тэмдгийг нэмсэн.
  Одоогийн хичээлүүд ашигладаггүй тул детерминизм хөндөгдөөгүй (`check:determinism`).
- **e2e** (`e2e/`): vite dev сервер + headless Chrome (хуурамч микрофон) дээр бодит бичлэг/субтитр/take/upload/replay/dev-save.
  `window.__boardApi`/`__boardPlayer` нь **зөвхөн dev** (`import.meta.env.DEV`)-д.

### Deploy
`deploy/nginx-board.conf` (SPA fallback, `sw.js`/`lessons/` no-cache, hash-тай assets immutable, microphone Permissions-Policy),
`deploy/deploy.sh` (шалгалт ногоон бол build + rsync; `DEPLOY_TARGET` шаардлагатай), `.github/workflows/ci.yml`
(CI-ийн e2e алхам энэ машинд туршигдаагүй). PWA: шинэ хувилбар бэлэн болоход «шинэчлэх» товч гарна (бичиж байхад авто-шинэчлэхгүй).

### Огноо (2026-10-03)
Огноог хичээлийн **эхний самбарт нэг удаа** бичнэ. Дараагийн самбаруудад арилгалгүй, бичилтгүйгээр шууд харагдана
(`planBoard()` нь огнооны зураасанд `sticky` тэмдэг тавина; `player.js` тэднийг самбар эхлэхэд шууд тавьж, `timeline.js` 0 хугацаатай тооцно).
Геометр/random өөрчлөгдөөгүй тул `check:determinism` хэвээр. «Огноо» = `lesson.date`-тэй тэнцүү `write` текст ба `header` алхмын огноо.

### Автомат бичлэг (autoplay) — сурталчилгаа
Хичээлийн JSON-д `"autoplay": true` бол **R** дарахад бичлэг эхэлж, бүх самбар эхнээс нь өөрөө дараалан бичигдэнэ
(багш `Enter` дарахгүй), самбар бүрийн дараа `board.hold` мс (анхдагч 3500) хүлээж, сүүлийн самбарын дараа бичлэг ӨӨРӨӨ хаагдан
видео + бүлэг + хадмал татагдана / (тохируулсан бол) серверт орно. `R` / `Esc` — дунд нь зогсооно. Хадмал нь `notes` (багшийн тэмдэглэл)
биш `board.subtitle`-аас гарна. DSL: `autoplay: yes`, `pace: 2600 12` (бүх самбарын хурд/завсар), самбарт `subtitle:` ба `hold:`.
Жишээ: `promo-src/ma1b-week05.lesson.txt` (~80 сек).

**Дэвсгэр ая (яриагүй промо):** промо нь багшгүй тул яриа байхгүй — тэгэхээр бичихдээ
Тохиргоо → **Дуу → «Дуугүй»**-г сонгоод, дараа нь лицензтэй ая нэмнэ:

```bash
./scripts/music-mix.sh ~/promo.mp4 ~/music.mp3           # → promo-music.mp4
VOLUME=0.4 FADE=5 ./scripts/music-mix.sh …               # эзлэхүүн / fade-out тохируулах
```

Скрипт нь видеоны уртыг хэмжиж, аяг богино бол **давтаж**, төгсгөлд нь fade-out хийж,
h264 видеог дахин encode хийлгүй (`-c:v copy`) AAC аудио нэмнэ. Видеоны хуучин дуу
(микрофоны шуугиан) орхигдоно.

### Самбарын дуу (Nomad Labs TTS) — 2026-10-19
- **Үүсгэх:** `node scripts/make-audio.mjs promo/week05 --voice <id> --yes` (түлхүүр: `~/.nomad.env`, `chmod 600`; `--list-voices [--category education] [--page N]`).
  Текст = самбарын `audioText` (томьёог ҮГЭЭР: «икс квадрат нэмэх…»), байхгүй бол `subtitle`. 1 тэмдэгт = 4 кредит. Тооцоо л харуулах: `--yes`-гүй.
  Давтан ажиллуулахад текст өөрчлөгдөөгүй самбарыг алгасна (manifest, тогтмол Idempotency-Key). MP3 → `public/lessons/<курс>/audio/weekNN-boardN.mp3`.
  `dsl-build.mjs` нь дуу байвал самбарт `audio` замыг автоматаар холбоно (дахин бүтээхэд алдагдахгүй).
- **Тоглуулалт:** `board.audio` байвал самбар эхлэхэд дуу эхэлж, **зураг дууны хугацаанд (≈90%) багтахаар хурдалдаг/удааладаг** (0.5…3×).
  Autoplay-д самбар хоорондын хүлээлт = max(`hold`, дуу дуустал + 0.6 сек). Түр зогсоох/Esc нь дууг дагана. Сурагчийн горимд гулсуур дууг дагуулж шилжүүлнэ.
- **Бичлэг:** дуу + микрофон НЭГ дуут урсгалд нэгтгэгдэнэ (WebAudio bus); бичиж байхад колонкоор сонсогдохгүй (микрофонд орохгүйн тулд). Autoplay хичээлд микрофон шаардахгүй.
  Тохиргоо ⚙ → «Самбарын дууг тоглуулж, бичлэгт нэгтгэх».
- **Нөхцөл:** үүсгэсэн аудиог AI загвар сургахад ашиглахыг хориглоно; хууль/платформ шаардвал «AI-аар бүтээсэн» гэж тэмдэглэнэ. Аудио Nomad-д 7 хоног/3 сар/1 жил хадгалагдана — MP3-ийг өөрсдөө хадгална.
