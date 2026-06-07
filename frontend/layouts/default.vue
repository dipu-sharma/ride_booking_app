<template>
  <div class="min-h-screen bg-[#f8fafc] selection:bg-indigo-100">
    <!-- Modern Navigation -->
    <header class="fixed top-0 inset-x-0 z-[100] backdrop-blur-md bg-white/70 border-b border-slate-200/60">
      <nav class="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
        <!-- Logo -->
        <div class="flex items-center gap-3 group cursor-pointer" @click="navigateTo('/')">
          <div class="w-10 h-10 bg-gradient-to-tr from-indigo-600 to-violet-600 rounded-xl flex items-center justify-center shadow-lg shadow-indigo-200 group-hover:rotate-6 transition-transform">
            <i class="pi pi-bolt text-white text-xl"></i>
          </div>
          <span class="text-2xl font-black tracking-tight text-slate-900">
            Ride<span class="text-indigo-600">Flow</span>
          </span>
        </div>

        <!-- Navigation Links -->
        <div class="hidden md:flex items-center gap-10">
          <NuxtLink v-for="link in navLinks" :key="link.path" :to="link.path" 
                    class="text-sm font-semibold text-slate-600 hover:text-indigo-600 transition-colors relative after:absolute after:bottom-[-4px] after:left-0 after:w-0 after:h-[2px] after:bg-indigo-600 after:transition-all hover:after:w-full">
            {{ link.label }}
          </NuxtLink>
        </div>

        <!-- Auth Actions -->
        <div class="flex items-center gap-4">
          <template v-if="!authStore.token">
            <button @click="navigateTo('/login')" class="text-sm font-bold text-slate-700 hover:text-indigo-600 px-4 py-2 transition-colors">
              Sign In
            </button>
            <button @click="navigateTo('/signup')" 
                    class="bg-indigo-600 text-white text-sm font-bold px-6 py-2.5 rounded-full shadow-lg shadow-indigo-200 hover:bg-indigo-700 hover:-translate-y-0.5 transition-all">
              Join Now
            </button>
          </template>
          <template v-else>
            <div class="flex items-center gap-4 pl-4 border-l border-slate-200">
              <div class="text-right hidden sm:block">
                <p class="text-xs font-bold text-slate-900 leading-none mb-1">{{ authStore.user?.full_name }}</p>
                <p class="text-[10px] text-slate-400 font-medium uppercase tracking-wider">{{ authStore.user?.role }}</p>
              </div>
              <div @click="navigateTo('/profile')" class="w-10 h-10 rounded-full bg-slate-100 flex items-center justify-center cursor-pointer hover:ring-2 hover:ring-indigo-600/20 transition-all">
                <i class="pi pi-user text-slate-500"></i>
              </div>
            </div>
          </template>
        </div>
      </nav>
    </header>

    <main class="pt-20">
      <slot />
    </main>

    <footer class="bg-white border-t border-slate-200 mt-20 py-12">
      <div class="max-w-7xl mx-auto px-6 flex flex-col md:flex-row justify-between items-center gap-8">
        <div class="flex items-center gap-3 grayscale opacity-60">
          <div class="w-8 h-8 bg-slate-900 rounded-lg flex items-center justify-center">
            <i class="pi pi-bolt text-white text-sm"></i>
          </div>
          <span class="text-lg font-bold text-slate-900">RideFlow</span>
        </div>
        <p class="text-sm text-slate-400 font-medium italic">Redefining urban mobility for the next generation.</p>
        <div class="flex gap-6">
          <a href="#" class="text-slate-400 hover:text-indigo-600 transition-colors"><i class="pi pi-twitter"></i></a>
          <a href="#" class="text-slate-400 hover:text-indigo-600 transition-colors"><i class="pi pi-github"></i></a>
          <a href="#" class="text-slate-400 hover:text-indigo-600 transition-colors"><i class="pi pi-linkedin"></i></a>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { useAuthStore } from '~/store/auth';
const authStore = useAuthStore();

const navLinks = computed(() => {
  const links = [{ label: 'Home', path: '/' }];
  if (authStore.token) {
    if (authStore.user?.role === 'admin') {
      links.push({ label: 'Dashboard', path: '/admin/dashboard' });
    } else if (authStore.user?.role === 'driver') {
      links.push({ label: 'Driver Hub', path: '/driver/dashboard' });
    }
    links.push({ label: 'My Rides', path: '/rides' });
    links.push({ label: 'Profile', path: '/profile' });
  }
  return links;
});
</script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

body {
  font-family: 'Plus Jakarta Sans', sans-serif;
}

.p-button {
  border-radius: 9999px !important;
  font-weight: 700 !important;
  letter-spacing: -0.01em !important;
}

.p-inputtext {
  border-radius: 12px !important;
  border-color: #e2e8f0 !important;
  padding: 0.75rem 1rem !important;
  transition: all 0.2s !important;
}

.p-inputtext:focus {
  border-color: #6366f1 !important;
  box-shadow: 0 0 0 4px rgba(99, 102, 241, 0.1) !important;
}
</style>
