import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: null,
    loading: false
  }),
  actions: {
    async login(formData) {
      const config = useRuntimeConfig()
      this.loading = true
      try {
        const data = await $fetch(`${config.public.apiBase}/api/v1/auth/login`, {
          method: 'POST',
          body: formData
        })
        this.token = data.access_token
        await this.fetchProfile()
      } catch (error) {
        console.error('Login failed', error)
        throw error
      } finally {
        this.loading = false
      }
    },
    async signup(userData) {
      const config = useRuntimeConfig()
      this.loading = true
      try {
        return await $fetch(`${config.public.apiBase}/api/v1/auth/signup`, {
          method: 'POST',
          body: userData
        })
      } catch (error) {
        console.error('Signup failed', error)
        throw error
      } finally {
        this.loading = false
      }
    },
    async fetchProfile() {
      if (!this.token) return
      const config = useRuntimeConfig()
      try {
        const data = await $fetch(`${config.public.apiBase}/api/v1/users/me`, {
          headers: {
            Authorization: `Bearer ${this.token}`
          }
        })
        this.user = data
      } catch (error) {
        console.error('Fetch profile failed', error)
        this.logout()
      }
    },
    logout() {
      this.user = null
      this.token = null
    }
  },
  persist: true
})
