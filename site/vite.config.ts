import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const rootDir = path.dirname(fileURLToPath(import.meta.url))
const repoRoot = path.resolve(rootDir, '..')

export default defineConfig({
  base: './',
  plugins: [react()],
  resolve: {
    alias: {
      '@curriculum': path.resolve(repoRoot, 'curriculum'),
    },
  },
  server: {
    fs: {
      allow: [repoRoot],
    },
  },
})
