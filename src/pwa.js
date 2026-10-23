// PWA: service worker бүртгэл ба шинэ хувилбарын мэдэгдэл.
// Анхаар: бичиж байх үед авто-шинэчлэлт ХИЙХГҮЙ — App нь `rec.on` үед товчийг нууна.
export function setupPwa(onNeedRefresh) {
  if (typeof navigator === 'undefined' || !('serviceWorker' in navigator)) return;
  if (!import.meta.env?.PROD) return; // dev-д SW унтраалттай (devOptions.enabled: false)
  import('virtual:pwa-register')
    .then(({ registerSW }) => {
      const update = registerSW({
        immediate: true,
        onNeedRefresh: () => onNeedRefresh?.(update),
      });
    })
    .catch(() => { /* SW дэмжигдэхгүй — алгасна */ });
}

/** Таслагдсан SW/кэшийг гараар цэвэрлэх (хэрэглэгчид зориулсан escape hatch). */
export async function unregisterPwa() {
  try {
    const regs = await navigator.serviceWorker?.getRegistrations?.() || [];
    await Promise.all(regs.map(r => r.unregister()));
    const keys = await caches?.keys?.() || [];
    await Promise.all(keys.map(k => caches.delete(k)));
    return true;
  } catch {
    return false;
  }
}
