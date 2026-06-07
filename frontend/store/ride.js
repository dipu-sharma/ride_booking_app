import { defineStore } from 'pinia'
import { useAuthStore } from './auth'

export const useRideStore = defineStore('ride', {
  state: () => ({
    currentRide: null,
    history: [],
    loading: false
  }),
  actions: {
    async requestRide(rideData) {
      const authStore = useAuthStore()
      const config = useRuntimeConfig()
      this.loading = true
      try {
        const data = await $fetch(`${config.public.apiBase}/api/v1/rides/`, {
          method: 'POST',
          headers: {
            Authorization: `Bearer ${authStore.token}`
          },
          body: rideData
        })
        this.currentRide = data
        return data
      } catch (error) {
        console.error('Failed to book ride', error)
        throw error
      } finally {
        this.loading = false
      }
    },
    async fetchMyRides() {
      const authStore = useAuthStore()
      const config = useRuntimeConfig()
      try {
        const data = await $fetch(`${config.public.apiBase}/api/v1/rides/history`, {
          headers: {
            Authorization: `Bearer ${authStore.token}`
          }
        })
        this.history = data
      } catch (error) {
        console.error('Failed to fetch rides', error)
      }
    }
  }
})
