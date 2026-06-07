<template>
  <div class="max-w-4xl mx-auto py-12 px-6">
    <div class="flex items-center justify-between mb-12">
      <div>
        <h1 class="text-4xl font-[900] text-slate-900 tracking-tight">Profile Settings</h1>
        <p class="text-slate-500 font-medium">Manage your personal information.</p>
      </div>
      <UButton label="Logout" color="red" variant="soft" icon="i-heroicons-arrow-left-on-rectangle" @click="logout" size="lg" />
    </div>

    <div class="grid md:grid-cols-3 gap-10">
      <!-- Profile Card -->
      <div class="md:col-span-1">
        <div class="bg-white rounded-[40px] shadow-2xl shadow-indigo-100 border border-slate-100 p-8 text-center relative overflow-hidden group">
          <div class="relative z-10">
            <div class="w-32 h-32 bg-indigo-600 rounded-full flex items-center justify-center text-4xl text-white font-black mx-auto border-8 border-white shadow-xl mb-6">
              {{ profile.name.split(' ').map(n => n[0]).join('').toUpperCase() }}
            </div>
            <h2 class="text-2xl font-black text-slate-900 mb-1">{{ profile.name }}</h2>
            <p class="text-slate-400 font-bold text-xs uppercase tracking-widest mb-6">{{ authStore.user?.role }}</p>
            
            <div class="flex justify-center gap-2">
              <UBadge color="emerald" variant="subtle" size="xs" class="font-black uppercase tracking-wider">Verified</UBadge>
              <UBadge color="indigo" variant="subtle" size="xs" class="font-black uppercase tracking-wider">Prime Member</UBadge>
            </div>
          </div>
          <!-- Animated Background -->
          <div class="absolute inset-0 bg-indigo-50/30 -translate-y-full group-hover:translate-y-0 transition-transform duration-500"></div>
        </div>
      </div>

      <!-- Settings Form -->
      <div class="md:col-span-2 space-y-8">
        <div class="bg-white rounded-[40px] shadow-2xl shadow-indigo-100 border border-slate-100 p-10">
          <h3 class="text-lg font-black text-slate-900 mb-8 flex items-center gap-3">
            <UIcon name="i-heroicons-user-circle" class="text-indigo-600 w-6 h-6" />
            General Information
          </h3>
          
          <form @submit.prevent="saveProfile" class="space-y-8">
            <div class="grid sm:grid-cols-2 gap-8">
              <UFormGroup label="Display Name" name="name" :error="errors.name">
                <UInput v-model="profile.name" placeholder="Full Name" size="xl" />
              </UFormGroup>
              <UFormGroup label="Email (Primary)" name="email">
                <UInput v-model="profile.email" disabled size="xl" class="bg-slate-50" />
              </UFormGroup>
            </div>

            <UFormGroup label="Mobile Number" name="phone" :error="errors.phone">
              <UInput v-model="profile.phone" placeholder="+91 XXXX XXX XXX" size="xl" icon="i-heroicons-phone" />
            </UFormGroup>

            <div class="pt-4">
              <UButton type="submit" label="Save All Changes" size="xl"
                       class="bg-indigo-600 hover:bg-indigo-700 text-white font-black px-10 rounded-2xl shadow-xl shadow-indigo-100" 
                       :loading="saving" />
            </div>
          </form>
        </div>

        <div class="bg-slate-900 rounded-[40px] p-10 text-white shadow-2xl flex items-center justify-between">
          <div>
            <h3 class="text-xl font-black mb-2">Account Security</h3>
            <p class="text-slate-400 text-sm font-medium">Protect your account with high-grade encryption.</p>
          </div>
          <UButton label="Change Password" color="white" variant="ghost" icon="i-heroicons-lock-closed" size="lg" />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import { useAuthStore } from '~/store/auth';

definePageMeta({
  middleware: 'auth'
});

const authStore = useAuthStore();
const toast = useToast();

const profile = ref({
  name: authStore.user?.full_name || 'User',
  email: authStore.user?.email || '',
  phone: authStore.user?.phone_number || ''
});

const errors = reactive({
  name: '',
  phone: ''
});

const saving = ref(false);

const validateProfile = () => {
  let isValid = true;
  errors.name = !profile.value.name ? 'Required' : '';
  errors.phone = !profile.value.phone ? 'Required' : '';
  if (errors.name || errors.phone) isValid = false;
  return isValid;
};

const saveProfile = async () => {
  if (!validateProfile()) return;
  
  saving.value = true;
  try {
    // Logic to save profile
    await new Promise(resolve => setTimeout(resolve, 1000)); 
    toast.add({ title: 'Profile Updated', description: 'Your changes have been saved.', color: 'green' });
  } finally {
    saving.value = false;
  }
};

const logout = () => {
  authStore.logout();
  navigateTo('/login');
};
</script>
