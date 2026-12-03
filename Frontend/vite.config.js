import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          const modulePath = id.replaceAll('\\', '/');
          if (modulePath.includes('/node_modules/three/')) return 'three-vendor';
          if (modulePath.includes('/node_modules/@react-three/')) return 'react-three-vendor';
        },
      },
    },
  },
})
