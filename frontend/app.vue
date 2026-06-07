<template>
  <div id="rideflow-app-v3" class="font-sans antialiased text-slate-900 bg-slate-50 min-h-screen">
    <NuxtLayout>
      <NuxtPage />
    </NuxtLayout>
    
    <!-- Global UI Components -->
    <UNotifications />
    <UModals />
    <USlideovers />
  </div>
</template>

<style>
/* Custom Scrollbar for a premium feel */
::-webkit-scrollbar {
  width: 8px;
}
::-webkit-scrollbar-track {
  background: transparent;
}
::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 10px;
}
::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}
</style>
