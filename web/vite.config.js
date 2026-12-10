import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  base: './',
  plugins: [vue()],
  optimizeDeps: {
    exclude: ['onnxruntime-web', 'onnxruntime-web/wasm'],
  },
  server: {
    host: '127.0.0.1',
    port: 2008,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:1030',
        changeOrigin: true,
      },
    },
  },
})
