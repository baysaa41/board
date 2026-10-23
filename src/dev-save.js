// Dev сервер дээр хичээлийн JSON-ыг public/lessons/<course>/weekNN.json руу шууд бичих.
// Production (статик build) дээр endpoint байхгүй — devSaveAvailable() нь false.
// Файл байвал сервер 409 буцаана; `overwrite: true`-гээр л дарж бичнэ.
export async function saveLessonToRepo({ course, week, lesson, overwrite = false }) {
  const res = await fetch('/__save-lesson', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ course, week, lesson, overwrite }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const err = new Error(data.error || `HTTP ${res.status}`);
    err.exists = !!data.exists;
    throw err;
  }
  return data; // { ok, path, overwritten }
}

export const devSaveAvailable = () => import.meta.env?.DEV === true;
