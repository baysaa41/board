// App-ийн бүтэн render-ийн regression тест: хичээл сонгоход самбарын хуудас нээгдэх ёстой.
// (Энэ тест нь «хоосон хуудас» төрлийн алдааг — ж: useState/useCallback-ийн TDZ — барина.)
import { useEffect } from 'react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';

vi.mock('@excalidraw/excalidraw', () => ({
  Excalidraw: ({ excalidrawAPI }) => {
    useEffect(() => {
      excalidrawAPI?.({
        updateScene() {},
        getSceneElements: () => [],
        getAppState: () => ({ zoom: { value: 1 }, scrollX: 0, scrollY: 0 }),
        setActiveTool() {},
      });
    }, [excalidrawAPI]);
    return <div className="excalidraw-mock" />;
  },
  CaptureUpdateAction: { NEVER: 'never' },
  exportToSvg: async () => ({ outerHTML: '<svg/>' }),
}));

const lesson = {
  title: 'Философи · 1-р долоо хоног · Тест',
  program: 63,
  week: 1,
  date: '2026.10.05',
  parts: [{ id: 1, title: '1-р хэсэг · Тест', boards: [1, 2] }],
  boards: [
    { id: 1, title: 'Нээлт', minutes: 10, notes: 'Тайлбар', steps: [{ write: 'абв', at: [360, 300] }] },
    { id: 2, title: 'Дүгнэлт', minutes: 10, notes: 'Тайлбар 2', steps: [{ write: 'где', at: [360, 300] }] },
  ],
};

beforeEach(() => {
  // App нь AuthGate-гүйгээр render хийгддэг тул нэвтэрсэн төлөвийг шууд тавина.
  localStorage.setItem('board:auth', JSON.stringify({ access: 'test-token', user: { username: 'test' } }));
  history.replaceState(null, '', '/');
  global.fetch = vi.fn(async url => {
    const u = String(url);
    if (u.includes('index.json')) return { ok: true, json: async () => [{ path: 'philosophy/week01', title: lesson.title }] };
    if (u.includes('courses.json')) return { ok: true, json: async () => [{ id: 'philosophy', title: 'Философи', description: '16 долоо хоног' }] };
    if (u.includes('philosophy/week01.json')) return { ok: true, json: async () => lesson };
    return { ok: false, status: 404, json: async () => ({}) };
  });
});

describe('App — самбарын хуудас', () => {
  it('хөтөлбөр → долоо хоног → самбар руу алдаагүй шилжинэ', async () => {
    const { default: App } = await import('./App.jsx');
    render(<App />);

    // 1) хөтөлбөрийн жагсаалт
    const courseCard = await screen.findByText('Философи');
    await userEvent.click(courseCard);

    // 2) долоо хоногийн жагсаалт
    const weekCard = await screen.findByText(/1-р долоо хоног/);
    await userEvent.click(weekCard);

    // 3) самбарын хуудас ачаалагдав (унахгүй, хоосон биш)
    await waitFor(() => expect(document.querySelector('.excalidraw-mock')).toBeTruthy());
    expect(screen.getByTitle(/Хичээл эхлүүлэх/)).toBeInTheDocument();
    expect([...document.querySelectorAll('.board-btn')]).toHaveLength(2);
    // идэвхтэй самбар байхгүй ч тэмдэглэл панель ажиллана
    expect(document.querySelector('.notes')).toBeTruthy();
    expect(document.querySelector('.error')).toBeNull();
  });

  it('?board=2 deep link нь тухайн самбарыг сонгоно', async () => {
    history.replaceState(null, '', '/?course=philosophy&lesson=philosophy/week01&part=1&board=2');
    const { default: App } = await import('./App.jsx');
    render(<App />);
    await waitFor(() => expect(document.querySelector('.excalidraw-mock')).toBeTruthy());
    // 2-р самбар нь идэвхтэй (тэмдэглэлд түүний гарчиг харагдана)
    await waitFor(() => expect(screen.getByText('Самбар 2 — Дүгнэлт')).toBeInTheDocument());
  });
});
