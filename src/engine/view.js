// Самбарын «бичлэгийн хүрээ» ба байрлалын тогтмолууд — НЭГ эх сурвалж.
// Эндээс импортолно: src/App.jsx, src/recorder.js (шууд бус), scripts/preview.mjs,
// scripts/lint-layout.mjs, scripts/check-all.mjs, тестүүд.
// Анхаар: энэ модуль нь React/Excalidraw-гүй ЦЭВЭР файл байх ёстой (Node скриптүүд импортолдог).

/** Бичлэгийн 16:9 хүрээ (scene координат). Хичээлийн JSON-ийн координат үүнд багтана. */
export const VIEW = { x: 250, y: 60, w: 1600, h: 900 };

/** Байрлалын шалгалтын хүрээ (VIEW-ээс бага зэрэг өргөн — захын зайг зөвшөөрнө). */
export const FRAME = { x0: 250, y0: 60, x1: 1850, y1: 960 };

/** Тэмдэглэлийн (баруун) панелийн өргөн — CSS-ийн `.notes` ба `fit()`-ийн хооронд. */
export const NOTES_W = 320;

/** Excalidraw элемент (x, y нь тухайн элементийн эхлэл) → scene координат. */
export const boardWorldPoint = (el, [px, py]) => [el.x + px, el.y + py];
