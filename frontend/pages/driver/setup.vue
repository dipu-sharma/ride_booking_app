<template>
  <div class="max-w-4xl mx-auto py-12 px-6 text-center">
    <div class="bg-white rounded-[48px] p-12 border border-slate-100 shadow-2xl shadow-slate-100/50">
      <div class="w-24 h-24 bg-indigo-50 rounded-3xl flex items-center justify-center mx-auto mb-8">
        <i class="pi pi-car text-4xl text-indigo-600"></i>
      </div>
      <h1 class="text-4xl font-black text-slate-900 mb-4 tracking-tight">Driver Registration</h1>
      <p class="text-slate-500 font-medium mb-12 max-w-sm mx-auto">Please provide your vehicle details to start accepting rides on RideFlow.</p>

      <form @submit.prevent="saveVehicle" class="grid md:grid-cols-2 gap-8 text-left">
        <div class="flex flex-col gap-2 md:col-span-2">
          <label class="text-[10px] font-black uppercase tracking-[0.2em] text-slate-400 ml-1">Vehicle Type</label>
          <div class="grid grid-cols-3 gap-4">
            <div v-for="t in types" :key="t.id"
                 @click="form.type = t.id"
                 :class="['cursor-pointer p-4 rounded-2xl border-2 transition-all flex flex-col items-center gap-2', 
                          form.type === t.id ? 'border-indigo-600 bg-indigo-50 shadow-sm' : 'border-slate-100 bg-slate-50 hover:border-slate-200']">
              <UIcon :name="t.icon" :class="['w-8 h-8 transition-colors', form.type === t.id ? 'text-indigo-600' : 'text-slate-400']" />
              <span :class="['text-[10px] font-black uppercase tracking-widest', form.type === t.id ? 'text-indigo-700' : 'text-slate-400']">{{ t.label }}</span>
            </div>
          </div>
        </div>
        <div class="flex flex-col gap-2">
          <label class="text-[10px] font-black uppercase tracking-[0.2em] text-slate-400 ml-1">Make</label>
          <InputText v-model="form.make" placeholder="e.g. Maruti Suzuki" class="w-full" required />
        </div>
        <div class="flex flex-col gap-2">
          <label class="text-[10px] font-black uppercase tracking-[0.2em] text-slate-400 ml-1">Model</label>
          <InputText v-model="form.model" placeholder="e.g. Swift" class="w-full" required />
        </div>
        <div class="flex flex-col gap-2">
          <label class="text-[10px] font-black uppercase tracking-[0.2em] text-slate-400 ml-1">Year</label>
          <InputText v-model="form.year" type="number" placeholder="2023" class="w-full" required />
        </div>
        <div class="flex flex-col gap-2">
          <label class="text-[10px] font-black uppercase tracking-[0.2em] text-slate-400 ml-1">License Plate</label>
          <InputText v-model="form.license_plate" placeholder="DL 10 CP 1234" class="w-full" required />
        </div>
        <div class="flex flex-col gap-2 md:col-span-2">
          <label class="text-[10px] font-black uppercase tracking-[0.2em] text-slate-400 ml-1">Color</label>
          <InputText v-model="form.color" placeholder="White" class="w-full" required />
        </div>
        <div class="md:col-span-2 pt-4">
          <button type="submit" :disabled="loading"
                  class="w-full bg-slate-900 text-white font-black py-5 rounded-3xl hover:bg-slate-800 transition-all shadow-xl shadow-slate-200 disabled:opacity-50">
            <span v-if="!loading">Complete Setup</span>
            <i v-else class="pi pi-spin pi-spinner"></i>
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import InputText from 'primevue/inputtext';
import { useAuthStore } from '~/store/auth';

definePageMeta({ middleware: 'auth' });

const authStore = useAuthStore();
const loading = ref(false);
const form = reactive({ type: 'CAR', make: '', model: '', year: '', license_plate: '', color: '' });

const types = [
  { id: 'BIKE', label: '2-Wheeler', icon: 'i-heroicons-user' },
  { id: 'AUTO', label: '3-Wheeler', icon: 'i-heroicons-truck' },
  { id: 'CAR', label: '4-Wheeler', icon: 'i-heroicons-truck' }
];

const saveVehicle = async () => {
  const config = useRuntimeConfig();
  loading.value = true;
  try {
    await $fetch(`${config.public.apiBase}/api/v1/driver/vehicle`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${authStore.token}` },
      body: form
    });
    navigateTo('/driver/dashboard');
  } catch (e) {
    console.error('Registration failed');
  } finally {
    loading.value = false;
  }
};
</script>
