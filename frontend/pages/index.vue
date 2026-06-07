<template>
  <div class="relative overflow-hidden">
    <!-- Abstract Background Elements -->
    <div class="absolute top-0 right-0 -translate-y-1/2 translate-x-1/4 w-[800px] h-[800px] bg-indigo-50 rounded-full blur-3xl opacity-50"></div>
    <div class="absolute bottom-0 left-0 translate-y-1/2 -translate-x-1/4 w-[600px] h-[600px] bg-violet-50 rounded-full blur-3xl opacity-50"></div>

    <!-- Hero Section -->
    <section class="relative pt-20 pb-32 text-slate-900">
      <div class="max-w-7xl mx-auto px-6 grid lg:grid-cols-2 gap-16 items-center">
        <div>
          <UBadge variant="subtle" color="indigo" class="mb-6 rounded-full px-4 py-1">
            Standard Mapping Active
          </UBadge>
          <h1 class="text-7xl font-[800] text-slate-900 leading-[1.1] tracking-tight mb-8">
            The Smart Way to <br/>
            <span class="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-violet-600">Move Around.</span>
          </h1>
          <p class="text-xl text-slate-500 leading-relaxed mb-10 max-w-lg">
            Experience premium urban mobility with real-time tracking, transparent pricing, and world-class safety.
          </p>

          <!-- Search Card -->
          <div class="bg-white p-2 rounded-[32px] shadow-2xl shadow-indigo-100 border border-slate-100 max-w-md relative z-20">
            <div class="p-6 space-y-4">
              <UFormGroup name="pickup">
                <UInput v-model="pickup.address" placeholder="Enter pickup address..." 
                       size="xl" icon="i-heroicons-map-pin" 
                       @keyup.enter="searchAddress('pickup')"
                       class="rounded-2xl" />
              </UFormGroup>
              
              <UFormGroup name="dropoff">
                <UInput v-model="dropoff.address" placeholder="Where to? (Enter address)" 
                       size="xl" icon="i-heroicons-paper-airplane"
                       @keyup.enter="searchAddress('dropoff')"
                       class="rounded-2xl" />
              </UFormGroup>
              
              <Transition name="fade">
                <div v-if="estimatedFare" class="bg-indigo-50 p-6 rounded-2xl border border-indigo-100 space-y-4">
                  <div class="flex justify-between items-center">
                    <span class="text-indigo-600 font-black text-xs uppercase tracking-[0.2em]">Estimated Fare</span>
                    <span class="text-3xl font-black text-indigo-700 italic">₹{{ estimatedFare }}</span>
                  </div>
                  <p class="text-[10px] text-indigo-400 font-bold uppercase tracking-widest">~{{ estimatedDistance }} km route</p>
                  
                  <UButton block size="xl" label="Confirm Booking"
                           class="bg-indigo-600 hover:bg-indigo-700 text-white font-black rounded-xl py-4 shadow-lg shadow-indigo-100"
                           @click="handleBooking" :loading="bookingLoading" />
                </div>
              </Transition>

              <UButton v-if="!estimatedFare" block size="xl" label="Estimate Fare"
                       class="bg-slate-900 hover:bg-slate-800 text-white font-black rounded-2xl py-5 shadow-2xl"
                       @click="handleEstimate" :loading="loading" />
            </div>
          </div>
        </div>

        <!-- Leaflet Map Container -->
        <div class="relative h-[600px] w-full lg:h-[700px]">
          <div id="map" class="absolute inset-0 z-10 rounded-[48px] shadow-2xl border-8 border-white overflow-hidden bg-slate-100"></div>
          
          <!-- Map Overlay Guide -->
          <div class="absolute top-6 right-6 z-20 bg-white/90 backdrop-blur-sm px-6 py-3 rounded-full shadow-xl border border-slate-100 flex items-center gap-3">
            <div class="w-3 h-3 rounded-full bg-green-500 animate-pulse"></div>
            <span class="text-[10px] font-black uppercase text-slate-900 tracking-[0.2em]">Tap map to set points</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Trust Stats -->
    <section class="max-w-7xl mx-auto px-6 py-20 border-y border-slate-100">
      <div class="grid grid-cols-2 md:grid-cols-4 gap-12 text-center">
        <div v-for="stat in stats" :key="stat.label">
          <p class="text-4xl font-black text-slate-900 mb-2 tracking-tighter">{{ stat.value }}</p>
          <p class="text-[10px] text-slate-400 font-black uppercase tracking-[0.3em]">{{ stat.label }}</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue';
import { useAuthStore } from '~/store/auth';
import { useRideStore } from '~/store/ride';

const authStore = useAuthStore();
const rideStore = useRideStore();
const toast = useToast();

const pickup = reactive({ lat: null, lng: null, address: '' });
const dropoff = reactive({ lat: null, lng: null, address: '' });
const estimatedFare = ref(null);
const estimatedDistance = ref(null);
const loading = ref(false);
const bookingLoading = ref(false);

let map = null;
let pickupMarker = null;
let dropoffMarker = null;
let routeLine = null;

const handleEstimate = async () => {
  if (!pickup.lat || !dropoff.lat) {
    toast.add({ 
      title: 'Missing Locations', 
      description: 'Please select both pickup and destination points on the map.', 
      color: 'yellow',
      icon: 'i-heroicons-information-circle-20-solid'
    });
    return;
  }


  loading.value = true;
  try {
    const response = await fetch(`https://router.project-osrm.org/route/v1/driving/${pickup.lng},${pickup.lat};${dropoff.lng},${dropoff.lat}?overview=full&geometries=geojson`);
    const data = await response.json();
    
    if (data.routes && data.routes[0]) {
      const route = data.routes[0];
      const distanceKm = (route.distance / 1000).toFixed(2);
      estimatedDistance.value = distanceKm;
      estimatedFare.value = Math.max(10, Math.round(distanceKm * 3));

      // Draw route on map
      if (process.client) {
        const L = window.L;
        if (routeLine) map.removeLayer(routeLine);
        routeLine = L.geoJSON(route.geometry, {
          style: { color: '#6366f1', weight: 6, opacity: 0.8 }
        }).addTo(map);
        map.fitBounds(routeLine.getBounds(), { padding: [50, 50] });
      }
    }
  } catch (error) {
    console.error('Routing error:', error);
    toast.add({ title: 'Estimation Error', description: 'Could not calculate route.', color: 'red' });
  } finally {
    loading.value = false;
  }
};

const searchAddress = async (type) => {
  const query = type === 'pickup' ? pickup.address : dropoff.address;
  if (!query) return;

  try {
    const response = await fetch(`https://nominatim.openstreetmap.org/search?format=json&q=${encodeURIComponent(query)}&countrycodes=in`);
    const data = await response.json();
    if (data.length > 0) {
      const { lat, lon, display_name } = data[0];
      const coords = { lat: parseFloat(lat), lng: parseFloat(lon) };
      
      if (type === 'pickup') {
        pickup.lat = coords.lat; pickup.lng = coords.lng; pickup.address = display_name;
        updateMarker('pickup', coords);
      } else {
        dropoff.lat = coords.lat; dropoff.lng = coords.lng; dropoff.address = display_name;
        updateMarker('dropoff', coords);
      }
      map.setView([coords.lat, coords.lng], 15);
      if (pickup.lat && dropoff.lat) handleEstimate();
    }
  } catch (e) {
    console.error('Geocoding error:', e);
  }
};

const updateMarker = (type, coords) => {
  if (process.client) {
    const L = window.L;
    if (type === 'pickup') {
      if (pickupMarker) map.removeLayer(pickupMarker);
      pickupMarker = L.marker([coords.lat, coords.lng], { 
        icon: L.divIcon({ 
          html: '<div class="w-6 h-6 bg-indigo-600 rounded-full border-4 border-white shadow-lg shadow-indigo-100"></div>',
          className: ''
        }) 
      }).addTo(map);
    } else {
      if (dropoffMarker) map.removeLayer(dropoffMarker);
      dropoffMarker = L.marker([coords.lat, coords.lng], {
        icon: L.divIcon({ 
          html: '<div class="w-6 h-6 bg-rose-600 rounded-full border-4 border-white shadow-lg shadow-rose-100"></div>',
          className: ''
        }) 
      }).addTo(map);
    }
  }
};

const handleBooking = async () => {
  if (!authStore.token) {
    toast.add({ 
      title: 'Sign-in Required', 
      description: 'Please login to your account to book a ride.', 
      color: 'indigo',
      icon: 'i-heroicons-user-circle-20-solid'
    });
    setTimeout(() => navigateTo('/login'), 1000);
    return;
  }

  bookingLoading.value = true;
  try {
    await rideStore.requestRide({
      pickup_lat: pickup.lat,
      pickup_lng: pickup.lng,
      pickup_address: pickup.address,
      dropoff_lat: dropoff.lat,
      dropoff_lng: dropoff.lng,
      dropoff_address: dropoff.address
    });

    toast.add({ 
      title: 'Ride Confirmed!', 
      description: 'Your driver is being notified. Redirecting...', 
      color: 'green',
      icon: 'i-heroicons-check-circle-20-solid'
    });
    setTimeout(() => navigateTo('/rides'), 1500);
  } catch (error) {
    toast.add({ 
      title: 'Booking Error', 
      description: 'We could not process your request. Please try again.',
      color: 'red',
      icon: 'i-heroicons-x-circle-20-solid'
    });
  } finally {
    bookingLoading.value = false;
  }
};


onMounted(async () => {
  if (process.client) {
    const L = await import('leaflet');
    window.L = L;
    
    map = L.map('map', { zoomControl: false }).setView([28.6139, 77.2090], 13);
    L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png', {
      attribution: '©OpenStreetMap'
    }).addTo(map);

    L.control.zoom({ position: 'bottomright' }).addTo(map);

    map.on('click', (e) => {
      const { lat, lng } = e.latlng;
      if (!pickup.lat) {
        pickup.lat = lat; pickup.lng = lng;
        pickup.address = `${lat.toFixed(4)}, ${lng.toFixed(4)}`;
        updateMarker('pickup', pickup);
      } else if (!dropoff.lat) {
        dropoff.lat = lat; dropoff.lng = lng;
        dropoff.address = `${lat.toFixed(4)}, ${lng.toFixed(4)}`;
        updateMarker('dropoff', dropoff);
        handleEstimate();
      } else {
        if (pickupMarker) map.removeLayer(pickupMarker);
        if (dropoffMarker) map.removeLayer(dropoffMarker);
        if (routeLine) map.removeLayer(routeLine);
        pickup.lat = lat; pickup.lng = lng;
        pickup.address = `${lat.toFixed(4)}, ${lng.toFixed(4)}`;
        dropoff.lat = null; dropoff.lng = null; dropoff.address = '';
        estimatedFare.value = null;
        updateMarker('pickup', pickup);
      }
    });
  }
});

const stats = [
  { value: '2M+', label: 'Active Riders' },
  { value: '50k+', label: 'Verified Drivers' },
  { value: '4.9', label: 'Average Rating' },
  { value: '24/7', label: 'Support' }
];
</script>

<style scoped>
.fade-enter-active, .fade-leave-active { transition: opacity 0.5s; }
.fade-enter-from, .fade-leave-to { opacity: 0; }
</style>
