// Самбарыг SVG/PNG болгож татах, бүх самбарыг нэг хэвлэх цонхноос PDF болгох.
// Жинхэнэ canvas-ыг дахин тоглуулахгүй: buildBoardElements() нь ижил тогтвортой дүрс үүсгэнэ.
import { exportToSvg } from '@excalidraw/excalidraw';
import { buildBoardElements, filesFor } from './engine/elements.js';
import { VIEW } from './engine/view.js';

const exportOpts = (board, lesson, bg) => {
  const elements = buildBoardElements(board, lesson);
  return {
    elements,
    appState: { exportBackground: true, viewBackgroundColor: bg, exportWithDarkMode: false },
    files: filesFor(elements),
  };
};

/** Нэг самбарыг SVG текст болгоно. */
export async function boardSvg(board, lesson, bg) {
  const el = await exportToSvg(exportOpts(board, lesson, bg));
  return el.outerHTML;
}

/** Бүх самбарыг SVG файл болгож татна (board1.svg, board2.svg …). */
export async function downloadLessonSvgs(lesson, bg, onProgress) {
  const boards = lesson.boards || [];
  for (let i = 0; i < boards.length; i++) {
    const svg = await boardSvg(boards[i], lesson, bg);
    const url = URL.createObjectURL(new Blob([svg], { type: 'image/svg+xml' }));
    const a = document.createElement('a');
    a.href = url;
    a.download = `board${String(boards[i].id).padStart(2, '0')}.svg`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 10_000);
    onProgress?.(i + 1, boards.length);
    await new Promise(r => setTimeout(r, 120)); // хөтөч дараалан татахыг зөвшөөрөх завсар
  }
}

/**
 * Бүх самбарыг нэг хуудсанд хэвлэж PDF болгоно.
 * Цонхыг эхэнд нь (хэрэглэгчийн даралтын үед) нээх ёстой — popup blocker-оос зайлсхийх.
 */
export async function printLesson(lesson, bg, courseTitle = '') {
  const win = window.open('', '_blank');
  if (!win) throw new Error('Хөтөч шинэ цонх нээхийг хориглолоо');
  win.document.write('<p style="font:14px system-ui">Бэлдэж байна…</p>');

  const boards = lesson.boards || [];
  const svgs = [];
  for (const b of boards) svgs.push({ title: `${b.id} — ${b.title}`, svg: await boardSvg(b, lesson, bg) });

  win.document.open();
  win.document.write(`<!doctype html><html lang="mn"><head><meta charset="utf-8">
<title>${lesson.title || 'Самбар'}</title>
<style>
  @page { size: A4 landscape; margin: 10mm; }
  body { font: 12px/1.4 system-ui, sans-serif; color: #212529; }
  h1 { font-size: 16px; margin: 0 0 10px; }
  figure { margin: 0 0 12px; break-inside: avoid; page-break-inside: avoid; }
  figcaption { font-weight: 700; margin-bottom: 4px; }
  svg { width: 100%; height: auto; border: 1px solid #dee2e6; }
</style></head><body>
<h1>${courseTitle || ''} ${lesson.title || ''}</h1>
${svgs.map(s => `<figure><figcaption>Самбар ${s.title}</figcaption>${s.svg}</figure>`).join('\n')}
</body></html>`);
  win.document.close();
  setTimeout(() => { win.focus(); win.print(); }, 400);
  return svgs.length;
}

export const VIEW_BOX = VIEW; // экспорт нь VIEW хүрээтэй ижил координаттай
