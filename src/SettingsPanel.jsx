// Тохиргооны панель: бичлэгийн чанар, дуу (микрофон/дуугүй), дэвсгэр өнгө, экспорт.
// (Бичлэгийн үед л харагдах нүүрний элементүүдээс тусад нь — record/pause товчнууд .bar дотор.)
export default function SettingsPanel({ open, settings, onChange, mics = [], onRefreshMics, onExport, exporting, onClose }) {
  if (!open) return null;
  return (
    <div className="panel" role="dialog" aria-label="Тохиргоо">
      <div className="panel-head">
        <strong>Тохиргоо</strong>
        <button className="panel-x" onClick={onClose} title="Хаах">✕</button>
      </div>

      <label className="panel-row">
        <span>Чанар</span>
        <select value={settings.quality} onChange={e => onChange({ quality: e.target.value })}>
          {Object.entries(QUALITY_OPTIONS).map(([id, q]) => (
            <option key={id} value={id}>{q.label}</option>
          ))}
        </select>
      </label>

      <label className="panel-row">
        <span>Дуу</span>
        <select value={settings.audioSource} onChange={e => onChange({ audioSource: e.target.value })}>
          <option value="mic">Микрофон</option>
          <option value="none">Дуугүй (ая дараа нэмнэ)</option>
        </select>
      </label>

      <label className="panel-row">
        <span>Микрофон</span>
        <select
          value={settings.micDeviceId || ''}
          onChange={e => onChange({ micDeviceId: e.target.value || null })}
          onFocus={onRefreshMics}
          disabled={settings.audioSource === 'none'}
        >
          <option value="">Системийн анхдагч</option>
          {mics.map(m => <option key={m.deviceId} value={m.deviceId}>{m.label}</option>)}
        </select>
      </label>

      <label className="panel-row">
        <span>Дэвсгэр</span>
        <span className="panel-bg">
          {BG_CHOICES.map(c => (
            <button
              key={c}
              className={`bg-swatch ${settings.bg === c ? 'on' : ''}`}
              style={{ '--c': c }}
              onClick={() => onChange({ bg: c })}
              title={c}
              aria-label={`Дэвсгэр ${c}`}
            />
          ))}
        </span>
      </label>

      <label className="panel-row panel-check">
        <input type="checkbox" checked={settings.countdown} onChange={e => onChange({ countdown: e.target.checked })} />
        <span>Бичлэгийн өмнө 3-2-1 тоолуур</span>
      </label>
      <label className="panel-row panel-check">
        <input type="checkbox" checked={settings.autoPauseHidden} onChange={e => onChange({ autoPauseHidden: e.target.checked })} />
        <span>Таб далд болоход зураасыг түр зогсоох</span>
      </label>

      <label className="panel-row panel-check">
        <input type="checkbox" checked={settings.perBoard} onChange={e => onChange({ perBoard: e.target.checked })} />
        <span>Самбар бүрийг тусдаа файл (take) болгож бичих — R/T</span>
      </label>
      <label className="panel-row panel-check">
        <input type="checkbox" checked={settings.narration !== false} onChange={e => onChange({ narration: e.target.checked })} />
        <span>Самбарын дууг (нарраци) тоглуулж, бичлэгт нэгтгэх</span>
      </label>
      <label className="panel-row panel-check">
        <input type="checkbox" checked={settings.subtitles} onChange={e => onChange({ subtitles: e.target.checked })} />
        <span>«Тайлбар яриа»-аас субтитр (.vtt) гаргах</span>
      </label>

      <details className="panel-upload">
        <summary>Серверт оруулах (MathMinds клуб)</summary>
        <label className="panel-row">
          <span>URL</span>
          <input type="url" value={settings.uploadUrl} placeholder="https://…/api/club-videos/upload-recording/"
            onChange={e => onChange({ uploadUrl: e.target.value.trim() })} />
        </label>
        <label className="panel-row">
          <span>Token</span>
          <input type="password" value={settings.uploadToken} autoComplete="off" placeholder="Хоосон бол MathMinds нэвтрэлт"
            onChange={e => onChange({ uploadToken: e.target.value.trim() })} />
        </label>
        <label className="panel-row">
          <span>Клуб ID</span>
          <input type="number" min="1" value={settings.uploadClub} onChange={e => onChange({ uploadClub: e.target.value })} />
        </label>
        <p className="panel-hint">Token хоосон бол нэвтэрсэн MathMinds хэрэглэгчийн токеныг ашиглана. Бичлэг дууссаны дараа автоматаар S3 руу орж, <b>нийтлэгдээгүй</b> клубын видео болно.</p>
      </details>

      <div className="panel-actions">
        <button onClick={() => onExport?.('svg')} disabled={exporting}>
          {exporting === 'svg' ? '…' : 'SVG татах'}
        </button>
        <button onClick={() => onExport?.('print')} disabled={exporting}>
          {exporting === 'print' ? '…' : 'Бүх самбар → PDF'}
        </button>
      </div>
      <p className="panel-hint">
        Бичлэг нь зөвхөн самбарын 16:9 хэсгийг сонгосон дуутайгаа бичнэ. Таб харагдаж байх ёстой.
        «Дуугүй» горимд дэвсгэр аяг дараа нь <b>scripts/music-mix.sh</b>-ээр нэмнэ.
      </p>
    </div>
  );
}

// store.js-тэй ижил утгууд (энд давхарлахгүйн тулд экспортолсон)
export const QUALITY_OPTIONS = {
  '720p': { label: '720p · 30fps · 3 Mbps' },
  '1080p': { label: '1080p · 30fps · 6 Mbps' },
  '1080p60': { label: '1080p · 60fps · 12 Mbps' },
};
export const BG_CHOICES = ['#fffcf5', '#ffffff', '#f8f9fa', '#1e1e1e'];
