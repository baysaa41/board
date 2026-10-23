import { defineConfig } from 'vitest/config';

// Бодит Chrome (headless) дээр самбарын e2e тест: npm run e2e
export default defineConfig({
  test: {
    environment: 'node',
    include: ['e2e/**/*.e2e.mjs'],
    testTimeout: 90_000,
    hookTimeout: 60_000,
    fileParallelism: false,
  },
});
