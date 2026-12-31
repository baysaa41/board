import { describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import Home, { Weeks, groupByCategory } from './Home.jsx';

const index = [
  { path: 'philosophy/week01', title: 'Философи · 1-р долоо хоног · Философи гэж юу вэ?' },
  { path: 'philosophy/week02', title: 'Философи · 2-р долоо хоног · Сократын өмнөх философичид' },
  { path: 'math-grade6/week01', title: '6-р ангийн математик · 1-р долоо хоног · Эерэг, сөрөг тоо' },
];
const courses = [{ id: 'philosophy', title: 'Философи', description: '16 долоо хоног', count: 2 }];

describe('Home', () => {
  it('курс ба «Үргэлжлүүлэх» картыг харуулна', () => {
    render(<Home courses={courses} index={index} resume={{ course: 'philosophy', lesson: 'philosophy/week02', part: 2, board: 3 }} onResume={() => {}} />);
    expect(screen.getByText('Философи')).toBeInTheDocument();
    expect(screen.getByText('Үргэлжлүүлэх')).toBeInTheDocument();
    expect(screen.getByText(/2-р хэсэг · Самбар 3/)).toBeInTheDocument();
  });

  it('хайлт нь бүх курсын хичээлээс олж, нээхэд дуудна', async () => {
    const onOpen = vi.fn();
    render(<Home courses={courses} index={index} onOpen={onOpen} />);
    await userEvent.type(screen.getByLabelText('Хичээл хайх'), 'сократ');
    const hit = screen.getByText(/Сократын өмнөх/);
    expect(hit).toBeInTheDocument();
    await userEvent.click(hit.closest('button'));
    expect(onOpen).toHaveBeenCalledWith('philosophy', 'philosophy/week02');
  });
});

describe('Weeks', () => {
  it('явцын тэмдэг (✓ / ◐) харуулна', () => {
    render(
      <Weeks
        course={{ title: 'Философи' }}
        lessons={index.slice(0, 2)}
        onPick={() => {}}
        onBack={() => {}}
        statusOf={p => (p.endsWith('01') ? 'done' : 'partial')}
      />,
    );
    expect(screen.getByText('✓')).toBeInTheDocument();
    expect(screen.getByText('◐')).toBeInTheDocument();
  });
});

describe('groupByCategory', () => {
  const L = (path, cat, y, ol) => ({ path, title: `Аймаг, дүүргийн олимпиад · ${cat} · ${y}–${y + 1} (ММО-${ol}) · 5–6-р анги · Сэдэв ${path}` });
  const lessons = [L('d/week01', 'C', 2024, 61), L('d/week02', 'D', 2024, 61), L('d/week05', 'C', 2025, 62), L('d/week17', 'C', 2021, 58)];

  it('ангиллаар бүлэглэж, оныг буурахаар эрэмбэлнэ', () => {
    const g = groupByCategory(lessons);
    expect(g.map(x => x.cat)).toEqual(['C', 'D']);
    expect(g[0].items.map(x => x.l.path)).toEqual(['d/week05', 'd/week01', 'd/week17']);
    expect(g[0].items[0].p.short).toBe('62');
  });

  it('ангилалгүй гарчигтай бол null', () => {
    expect(groupByCategory([{ path: 'x/week01', title: 'Курс · 1-р долоо хоног · Сэдэв' }])).toBeNull();
  });

  it('Weeks дэд гарчиг харуулна', () => {
    render(<Weeks course={{ title: 'Анализ' }} lessons={lessons} onPick={() => {}} onBack={() => {}} />);
    expect(screen.getByRole('heading', { name: /C ангилал/ })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: /D ангилал/ })).toBeInTheDocument();
  });
});
