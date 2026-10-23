// Бичлэгийг MathMinds серверт (POST /api/club-videos/upload-recording/) оруулна.
// Backend нь S3 руу хадгалж, нийтлэгдээгүй ClubVideo үүсгэнэ (багш нийтлэнэ).
// Token-г тохиргоонд (localStorage) хадгална — энэ апп өөр origin тул MathMinds-ийн нэвтрэлт автоматаар ирэхгүй.

export function buildUploadForm({ blob, fileName, club, title, description = '', duration = '', subtitles = null }) {
  const form = new FormData();
  form.append('club', String(club));
  form.append('title', title);
  if (description) form.append('description', description);
  if (duration) form.append('duration', duration);
  form.append('video', blob, fileName);
  if (subtitles) form.append('subtitles', new Blob([subtitles], { type: 'text/vtt' }), 'subtitles.vtt');
  return form;
}

/** «1:05:09» / «5:30» (ClubVideo.duration) */
export function formatDuration(seconds) {
  const s = Math.max(0, Math.round(seconds || 0));
  const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), r = s % 60;
  const mm = String(m).padStart(h ? 2 : 1, '0'), rr = String(r).padStart(2, '0');
  return h ? `${h}:${mm}:${rr}` : `${mm}:${rr}`;
}

/**
 * @param opts {url, token, form, onProgress(0..1)}
 * @returns Promise<object> серверийн JSON (ClubVideo)
 */
export function uploadRecording({ url, token, form, onProgress }) {
  return new Promise((resolve, reject) => {
    const xhr = new XMLHttpRequest();
    xhr.open('POST', url);
    if (token) xhr.setRequestHeader('Authorization', `Bearer ${token}`);
    xhr.upload.onprogress = e => { if (e.lengthComputable) onProgress?.(e.loaded / e.total); };
    xhr.onerror = () => reject(new Error('сүлжээний алдаа'));
    xhr.onload = () => {
      let data = {};
      try { data = JSON.parse(xhr.responseText); } catch { /* JSON биш */ }
      if (xhr.status >= 200 && xhr.status < 300) resolve(data);
      else reject(new Error(data.detail || `HTTP ${xhr.status}`));
    };
    xhr.send(form);
  });
}

export const uploadConfigured = s => !!(s.uploadUrl && s.uploadToken && s.uploadClub);
