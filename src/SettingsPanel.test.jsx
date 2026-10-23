// Тохиргооны панель: дууны горим (микрофон / дуугүй) сонголт ба түүний хамаарал.
import { describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import SettingsPanel from './SettingsPanel.jsx';

const BASE = {
  bg: '#fffcf5', quality: '1080p', micDeviceId: null, audioSource: 'mic',
  autoPauseHidden: true, countdown: true, perBoard: false, subtitles: true,
  uploadUrl: '', uploadToken: '', uploadClub: '',
};

const setup = (patch = {}) => {
  const onChange = vi.fn();
  render(
    <SettingsPanel
      open
      settings={{ ...BASE, ...patch }}
      onChange={onChange}
      onClose={() => {}}
    />
  );
  return { onChange };
};

describe('SettingsPanel — дуу', () => {
  it('«Дуугүй» сонгоход audioSource: none дамжуулна', async () => {
    const { onChange } = setup();
    await userEvent.selectOptions(screen.getByRole('combobox', { name: 'Дуу' }), 'none');
    expect(onChange).toHaveBeenCalledWith({ audioSource: 'none' });
  });

  it('дуугүй горимд микрофоны сонголт идэвхгүй', () => {
    setup({ audioSource: 'none' });
    expect(screen.getByRole('combobox', { name: 'Микрофон' })).toBeDisabled();
  });

  it('микрофон горимд микрофоны сонголт идэвхтэй', () => {
    setup({ audioSource: 'mic' });
    expect(screen.getByRole('combobox', { name: 'Микрофон' })).toBeEnabled();
  });
});
