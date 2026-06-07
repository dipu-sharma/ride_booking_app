<template>
  <div class="max-w-7xl mx-auto py-12 px-6">
    <div class="mb-12 flex justify-between items-end">
      <div>
        <h1 class="text-4xl font-black text-slate-900 tracking-tight italic">Driver Live Hub</h1>
        <p class="text-slate-500 font-medium mt-1">Real-time ride management & tracking.</p>
      </div>
      <div v-if="activeRide" class="bg-indigo-600 text-white px-6 py-3 rounded-2xl shadow-xl animate-pulse">
        <span class="font-black uppercase tracking-widest text-xs">Active Trip In Progress</span>
      </div>
    </div>

    <div class="grid lg:grid-cols-3 gap-8">
      <!-- Left: Status & Vehicle -->
      <div class="space-y-6">
        <div class="bg-white p-8 rounded-[40px] border border-slate-100 shadow-2xl shadow-slate-100/50">
          <div class="flex items-center justify-between mb-8">
            <h3 class="text-xl font-black text-slate-900">Your Status</h3>
            <UToggle v-model="isOnline" @change="toggleStatus" />
          </div>
          <div :class="['p-4 rounded-2xl text-center transition-colors', isOnline ? 'bg-emerald-50 text-emerald-700' : 'bg-slate-50 text-slate-400']">
            <p class="font-black uppercase tracking-widest text-xs">{{ isOnline ? 'You are Online' : 'You are Offline' }}</p>
          </div>
        </div>

        <div v-if="vehicle" class="bg-slate-900 p-8 rounded-[40px] text-white shadow-2xl">
          <p class="text-slate-500 font-black uppercase tracking-widest text-[10px] mb-6">Registered Vehicle</p>
          <div class="flex items-center gap-6">
            <div class="w-16 h-16 bg-white/10 rounded-2xl flex items-center justify-center">
              <i class="pi pi-car text-2xl"></i>
            </div>
            <div>
              <p class="text-xl font-black">{{ vehicle.make }} {{ vehicle.model }}</p>
              <p class="font-bold text-slate-400 text-sm">{{ vehicle.license_plate }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Center/Right: Map -->
      <div class="lg:col-span-2">
        <div class="bg-white p-2 rounded-[48px] shadow-2xl shadow-indigo-100 border border-slate-100 overflow-hidden relative">
          <div id="driver-map" class="h-[600px] w-full rounded-[40px]"></div>
          
          <!-- Floating Ride Request Notification -->
          <div v-if="newRequest" class="absolute top-8 inset-x-8 z-[1000] animate-bounce-slow">
            <div class="bg-white p-8 rounded-[32px] shadow-2xl border border-indigo-100 flex items-center justify-between">
              <div>
                <p class="text-indigo-600 font-black uppercase tracking-widest text-[10px] mb-1">New Ride Request</p>
                <p class="text-xl font-black text-slate-900">₹{{ newRequest.fare }} • {{ newRequest.distance }}km</p>
              </div>
              <div class="flex gap-3">
                <button @click="rejectRide" class="px-6 py-3 rounded-xl font-bold text-slate-400 hover:bg-slate-50 transition-colors">Decline</button>
                <button @click="acceptRide" class="px-8 py-3 rounded-xl font-black bg-indigo-600 text-white shadow-lg shadow-indigo-200 hover:bg-indigo-700 transition-all">Accept</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { useAuthStore } from '~/store/auth';

definePageMeta({ middleware: 'auth' });

const authStore = useAuthStore();
const isOnline = ref(false);
const vehicle = ref(null);
const activeRide = ref(null);
const newRequest = ref(null);
let map = null;
let marker = null;
let socket = null;

const fetchVehicle = async () => {
  const config = useRuntimeConfig();
  try {
    const data = await $fetch(`${config.public.apiBase}/api/v1/driver/vehicle`, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    });
    vehicle.value = data;
  } catch (e) {
    navigateTo('/driver/setup');
  }
};

const setupWebSocket = () => {
  // Connecting directly to the backend on port 8000 to bypass proxy issues
  const host = window.location.hostname;
  socket = new WebSocket(`ws://${host}:8000/ws/${authStore.user.id}`);
  
  socket.onmessage = (event) => {
    const data = JSON.parse(event.data);
    if (data.type === 'new_ride_request') {
      newRequest.value = data;
    }
  };
};

const toggleStatus = () => {
  if (isOnline.value) {
    startLocationTracking();
  } else {
    stopLocationTracking();
  }
};

let watchId = null;
const startLocationTracking = () => {
  if (navigator.geolocation) {
    watchId = navigator.geolocation.watchPosition((pos) => {
      const { latitude, longitude } = pos.coords;
      
      // Update local marker
      if (marker) marker.setLatLng([latitude, longitude]);
      map.setView([latitude, longitude]);

      // Send to server via WebSocket
      if (socket && socket.readyState === WebSocket.OPEN) {
        socket.send(JSON.stringify({
          type: 'location_update',
          lat: latitude,
          lng: longitude,
          rider_id: activeRide.value?.rider_id // Sync with rider if on a trip
        }));
      }
    });
  }
};

const stopLocationTracking = () => {
  if (watchId) navigator.geolocation.clearWatch(watchId);
};

const acceptRide = async () => {
  // Call API to accept, then set activeRide
  activeRide.value = newRequest.value;
  newRequest.value = null;
};

onMounted(async () => {
  await fetchVehicle();
  setupWebSocket();

  if (process.client) {
    const L = await import('leaflet');
    map = L.map('driver-map', { zoomControl: false }).setView([28.6139, 77.2090], 15);
    L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png').addTo(map);
    
    const getDriverIcon = (type) => {
      let iconClass = 'pi-car';
      if (type === 'BIKE') iconClass = 'pi-user';
      if (type === 'AUTO') iconClass = 'pi-truck';
      
      return L.divIcon({
        html: `<div class="w-12 h-12 bg-indigo-600 rounded-2xl flex items-center justify-center border-4 border-white shadow-2xl rotate-45"><i class="pi ${iconClass} text-white text-xl -rotate-45"></i></div>`,
        className: '',
        iconSize: [48, 48]
      });
    };

    marker = L.marker([28.6139, 77.2090], {
      icon: getDriverIcon(vehicle.value?.type || 'CAR')
    }).addTo(map);
  }
});

onUnmounted(() => {
  stopLocationTracking();
  if (socket) socket.close();
});
</script>
