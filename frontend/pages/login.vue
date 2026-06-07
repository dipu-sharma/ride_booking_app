<template>
  <div class="min-h-[calc(100vh-80px)] flex items-center justify-center p-6 bg-slate-50/50">
    <div class="max-w-[1000px] w-full grid md:grid-cols-2 bg-white rounded-[40px] shadow-2xl shadow-indigo-100 overflow-hidden border border-slate-100">
      
      <!-- Left: Marketing -->
      <div class="hidden md:flex flex-col justify-between p-12 bg-indigo-600 text-white relative overflow-hidden">
        <div class="relative z-10">
          <div class="w-12 h-12 bg-white/20 backdrop-blur-md rounded-2xl flex items-center justify-center mb-8">
            <UIcon name="i-heroicons-bolt" class="text-white text-3xl" />
          </div>
          <h2 class="text-4xl font-black leading-tight mb-4">Fastest way to get where you're going.</h2>
          <p class="text-indigo-100 text-lg">Safe, reliable, and premium rides for everyone.</p>
        </div>
        <div class="absolute bottom-[-100px] right-[-100px] w-80 h-80 bg-indigo-500 rounded-full opacity-50 blur-3xl"></div>
      </div>

      <!-- Right: Form -->
      <div class="p-12 md:p-16">
        <div class="mb-10">
          <h1 class="text-3xl font-black text-slate-900 mb-2">Welcome Back</h1>
          <p class="text-slate-400 font-medium">Please enter your credentials.</p>
        </div>

        <form class="space-y-6" @submit.prevent="handleLogin">
          <UFormGroup label="Email" name="email" :error="errors.email">
            <UInput v-model="email" type="email" placeholder="name@company.com" size="lg" icon="i-heroicons-envelope" />
          </UFormGroup>
          
          <UFormGroup label="Password" name="password" :error="errors.password">
            <template #label>
              <div class="flex justify-between w-full">
                <span>Password</span>
                <a href="#" class="text-indigo-600 font-bold text-xs hover:underline">Forgot?</a>
              </div>
            </template>
            <UInput v-model="password" type="password" placeholder="••••••••" size="lg" icon="i-heroicons-lock-closed" />
          </UFormGroup>

          <div class="flex items-center justify-between">
            <UCheckbox v-model="remember" label="Remember me" />
          </div>

          <UButton type="submit" :loading="loading" block size="xl"
                   class="bg-slate-900 hover:bg-slate-800 text-white font-black rounded-2xl py-4 shadow-xl">
            Sign In
          </UButton>

          <div class="text-center pt-6">
            <p class="text-sm font-bold text-slate-500">
              New to RideFlow? 
              <NuxtLink to="/signup" class="text-indigo-600 hover:underline ml-1">Create Account</NuxtLink>
            </p>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import { useAuthStore } from '~/store/auth';

const email = ref('');
const password = ref('');
const remember = ref(false);
const authStore = useAuthStore();
const loading = ref(false);
const toast = useToast();

const errors = reactive({ email: '', password: '' });

const validateForm = () => {
  let isValid = true;
  errors.email = !email.value ? 'Required' : !/^\S+@\S+\.\S+$/.test(email.value) ? 'Invalid email' : '';
  errors.password = !password.value ? 'Required' : '';
  if (errors.email || errors.password) isValid = false;
  return isValid;
};

const handleLogin = async () => {
  if (!validateForm()) return;
  loading.value = true;
  try {
    const formData = new FormData();
    formData.append('username', email.value);
    formData.append('password', password.value);
    await authStore.login(formData);
    
    if (authStore.token) {
      toast.add({ 
        title: 'Successfully logged in', 
        description: 'Welcome back to RideFlow!',
        color: 'green', 
        icon: 'i-heroicons-check-circle-20-solid' 
      });
      // Give the user time to see the toast
      setTimeout(() => navigateTo('/rides'), 1000);
    }
  } catch (error) {
    toast.add({ 
      title: 'Login Failed', 
      description: error.data?.detail || 'Please check your email and password.', 
      color: 'red', 
      icon: 'i-heroicons-exclamation-triangle-20-solid' 
    });
  } finally {
    loading.value = false;
  }
};
</script>
