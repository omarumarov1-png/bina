import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { VitePWA } from "vite-plugin-pwa";

export default defineConfig({
  base: "./",
  plugins: [
    react(),
    VitePWA({
      registerType: "autoUpdate",
      includeAssets: ["icon.svg"],
      manifest: {
        name: "Бина — понимать Тору", short_name: "Бина", lang: "ru", start_url: "./", display: "standalone",
        background_color: "#FFFFFF", theme_color: "#1D3F73",
        icons: [{ src: "icon-192.png", sizes: "192x192", type: "image/png" }, { src: "icon-512.png", sizes: "512x512", type: "image/png" }, { src: "icon-512.png", sizes: "512x512", type: "image/png", purpose: "maskable" }],
      },
      workbox: {
        globPatterns: ["*.{js,css,html,svg,png}", "assets/*", "data/lemmas.json", "data/examples.json", "data/books.json", "data/chapter_stats.json", "data/affixes.json", "data/reading.json", "audio/w/*.mp3", "audio/r/l/*.mp3"],
        maximumFileSizeToCacheInBytes: 3 * 1024 * 1024,
        runtimeCaching: [
          { urlPattern: /\/data\/ch\/\d+\.json(\?.*)?$/, handler: "StaleWhileRevalidate", options: { cacheName: "torah-text-v1", expiration: { maxEntries: 200 } } },
        ],
      },
    }),
  ],
});
