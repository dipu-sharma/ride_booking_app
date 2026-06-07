<template>
  <div class="max-w-7xl mx-auto py-12 px-6">
    <div class="flex items-center justify-between mb-12">
      <h1 class="text-4xl font-black text-slate-900 tracking-tight italic">Active Journey</h1>
      <div v-if="activeRide" class="bg-indigo-600 text-white px-6 py-2 rounded-full font-black text-xs uppercase tracking-widest animate-pulse shadow-lg shadow-indigo-100">
        Live Tracking
      </div>
    </div>

    <div v-if="activeRide" class="grid lg:grid-cols-3 gap-8 mb-12">
      <!-- Ride Info Card -->
      <div class="space-y-6">
        <div class="bg-white p-8 rounded-[40px] border border-slate-100 shadow-2xl shadow-slate-100/50">
          <p class="text-slate-400 font-black uppercase tracking-[0.2em] text-[10px] mb-6">Driver Information</p>
          <div class="flex items-center gap-6">
            <div class="w-16 h-16 bg-slate-100 rounded-full flex items-center justify-center text-slate-400">
              <i class="pi pi-user text-2xl"></i>
            </div>
            <div>
              <p class="text-xl font-black text-slate-900">{{ activeRide.driver?.full_name || 'Finding Driver...' }}</p>
              <div v-if="activeRide.driver" class="flex items-center gap-1 text-amber-500">
                <i class="pi pi-star-fill text-xs"></i>
                <span class="text-sm font-black italic">4.9</span>
              </div>
            </div>
          </div>
          <div class="mt-8 pt-8 border-t border-slate-50 flex justify-between items-center" v-if="activeRide.driver?.vehicle">
            <div>
              <p class="text-[10px] font-black uppercase text-slate-400 tracking-widest mb-1">Vehicle</p>
              <p class="font-bold text-slate-900">{{ activeRide.driver.vehicle.color }} {{ activeRide.driver.vehicle.make }} {{ activeRide.driver.vehicle.model }}</p>
            </div>
            <p class="text-lg font-black text-indigo-600 italic">{{ activeRide.driver.vehicle.license_plate }}</p>
          </div>
        </div>

        <div class="bg-indigo-600 p-8 rounded-[40px] text-white shadow-2xl shadow-indigo-100">
          <p class="text-indigo-200 font-black uppercase tracking-[0.2em] text-[10px] mb-4">Journey Stats</p>
          <div class="grid grid-cols-2 gap-8">
            <div>
              <p class="text-[10px] font-bold text-indigo-300 uppercase tracking-widest mb-1">Est. Arrival</p>
              <p class="text-2xl font-black italic">4 mins</p>
            </div>
            <div>
              <p class="text-[10px] font-bold text-indigo-300 uppercase tracking-widest mb-1">Total Fare</p>
              <p class="text-2xl font-black italic">₹{{ activeRide.fare }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Live Tracking Map -->
      <div class="lg:col-span-2">
        <div class="bg-white p-2 rounded-[48px] shadow-2xl shadow-indigo-100 border border-slate-100 overflow-hidden relative">
          <div id="rider-map" class="h-[500px] w-full rounded-[40px]"></div>
          <!-- Status Banner -->
          <div class="absolute bottom-10 inset-x-10 z-[1000]">
            <div class="bg-white/90 backdrop-blur-md p-6 rounded-3xl shadow-2xl border border-slate-100 flex items-center justify-between">
              <div class="flex items-center gap-4">
                <div class="w-10 h-10 bg-emerald-100 rounded-xl flex items-center justify-center text-emerald-600">
                  <i class="pi pi-map text-xl"></i>
                </div>
                <p class="font-bold text-slate-700">Driver is approaching your location</p>
              </div>
              <button class="px-6 py-2 rounded-xl bg-slate-900 text-white font-black text-xs hover:bg-slate-800 transition-all">Emergency Help</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- History Header -->
    <div class="flex items-center justify-between mb-8">
      <h2 class="text-2xl font-black text-slate-900 tracking-tight">Trip History</h2>
      <div class="flex gap-2">
        <Button label="Completed" severity="secondary" rounded />
        <Button label="Upcoming" severity="secondary" text rounded />
      </div>
    </div>

    <!-- Rides List -->
    <div class="space-y-4">
      <div v-for="ride in rides" :key="ride.id" 
           class="bg-white rounded-3xl shadow-sm border border-slate-100 p-8 hover:shadow-xl hover:shadow-slate-100 transition-all cursor-pointer group">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
          <div class="flex items-start gap-6">
            <div class="w-14 h-14 bg-slate-50 rounded-2xl flex items-center justify-center text-slate-400 group-hover:bg-indigo-50 group-hover:text-indigo-600 transition-colors">
              <i class="pi pi-car text-2xl"></i>
            </div>
            <div>
              <div class="flex items-center gap-3 mb-1">
                <span class="font-black text-xl text-slate-900 tracking-tight">{{ ride.destination }}</span>
                <Tag :value="ride.status" :severity="getStatusSeverity(ride.status)" />
              </div>
              <p class="text-slate-400 font-bold text-sm flex items-center gap-2">
                <i class="pi pi-calendar"></i>
                {{ ride.date }} • {{ ride.time }}
              </p>
            </div>
          </div>

          <div class="flex items-center justify-between md:justify-end gap-10 w-full md:w-auto border-t border-slate-50 md:border-none pt-6 md:pt-0">
            <div class="text-right">
              <div class="text-3xl font-[900] text-slate-900 tracking-tighter italic">₹{{ ride.fare }}</div>
              <div class="text-[10px] text-slate-300 uppercase tracking-widest font-black">Total Paid</div>
            </div>
            <div class="w-12 h-12 rounded-full bg-slate-50 flex items-center justify-center text-slate-300 group-hover:bg-indigo-600 group-hover:text-white transition-all">
              <i class="pi pi-chevron-right"></i>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import Button from 'primevue/button';
import Tag from 'primevue/tag';
import { useAuthStore } from '~/store/auth';

definePageMeta({ middleware: 'auth' });

const authStore = useAuthStore();
const activeRide = ref(null);
let map = null;
let driverMarker = null;
let riderMarker = null;
let socket = null;

const rides = ref([]);

const setupWebSocket = () => {
  // Connecting directly to the backend on port 8000 to bypass proxy issues
  const host = window.location.hostname;
  socket = new WebSocket(`ws://${host}:8000/ws/${authStore.user.id}`);
  
  socket.onmessage = (event) => {
    const data = JSON.parse(event.data);
    if (data.type === 'driver_location') {
      if (driverMarker) driverMarker.setLatLng([data.lat, data.lng]);
    }
  };
};

const getStatusSeverity = (status) => {
  switch (status) {
    case 'Completed': return 'success';
    case 'Cancelled': return 'danger';
    default: return 'warning';
  }
};

// Watch for changes in activeRide to trigger map initialization
watch(activeRide, (newVal) => {
  if (newVal && !map) {
    initMap();
  }
});

onMounted(async () => {
  // In a real app, we fetch the active ride from the store
  // activeRide.value = await rideStore.fetchCurrentActiveRide(); 
  activeRide.value = null; 
  setupWebSocket();

  // Only initialize map if we have an active ride (and thus the container exists)
  if (process.client && activeRide.value) {
    initMap();
  }
});

const initMap = async () => {
  const L = await import('leaflet');
  // Wait for Vue to render the v-if="activeRide" block
  await nextTick();
  
  const container = document.getElementById('rider-map');
  if (!container) return;

  map = L.map('rider-map', { zoomControl: false }).setView([28.6139, 77.2090], 15);
  L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png').addTo(map);
  
  riderMarker = L.marker([28.6139, 77.2090], {
    icon: L.divIcon({
      html: '<div class="w-6 h-6 bg-indigo-600 rounded-full border-4 border-white shadow-lg shadow-indigo-100"></div>',
      className: ''
    })
  }).addTo(map);
// Live Driver Marker with dynamic icon
const getDriverIcon = (type) => {
  let iconClass = 'pi-car';
  if (type === 'BIKE') iconClass = 'pi-user';
  if (type === 'AUTO') iconClass = 'pi-truck';

  return L.divIcon({
    html: `<div class="w-10 h-10 bg-slate-900 rounded-2xl flex items-center justify-center border-4 border-white shadow-2xl rotate-45"><i class="pi ${iconClass} text-white text-xs -rotate-45"></i></div>`,
    className: '',
    iconSize: [40, 40]
  });
};

driverMarker = L.marker([28.6120, 77.2070], {
  icon: getDriverIcon(activeRide.value?.driver?.vehicle?.type || 'CAR')
}).addTo(map);

};

onUnmounted(() => {
  if (socket) socket.close();
});
</script>
