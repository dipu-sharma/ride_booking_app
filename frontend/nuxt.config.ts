// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: '2024-04-03',
  srcDir: '.',
  devtools: { enabled: true },
  runtimeConfig: {
    public: {
      apiBase: 'http://localhost:8000',
      googleMapsApiKey: process.env.GOOGLE_MAPS_API_KEY || 'AIzaSyAvuxbbY8b2h1AR4Tn2xeptq5np-jq1084'
    }
  },
  modules: [
    '@nuxt/ui',
    '@pinia/nuxt',
    '@primevue/nuxt-module',
    '@pinia-plugin-persistedstate/nuxt',
    '@vueuse/nuxt'
  ],
  ui: {
    notifications: {
      position: 'top-right'
    }
  },
  pinia: {
    storesDirs: ['./store/**'],
  },
  primevue: {
    options: {
      ripple: true,
      theme: 'aura'
    }
  },
  css: [
    'leaflet/dist/leaflet.css'
  ]
})
