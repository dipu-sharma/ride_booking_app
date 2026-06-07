import { useAuthStore } from '~/store/auth'

export default defineNuxtRouteMiddleware((to, from) => {
  const authStore = useAuthStore()

  // If user is not logged in, redirect to login page
  if (!authStore.token) {
    return navigateTo('/login')
  }
})
