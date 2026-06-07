<template>
  <div class="min-h-[calc(100vh-80px)] flex items-center justify-center p-6 bg-slate-50/50 text-slate-900">
    <div class="max-w-[1100px] w-full grid md:grid-cols-5 bg-white rounded-[40px] shadow-2xl shadow-indigo-100 overflow-hidden border border-slate-100">
      
      <!-- Left: Marketing -->
      <div class="hidden md:flex md:col-span-2 flex-col justify-center p-12 bg-indigo-600 text-white relative">
        <div class="relative z-10">
          <h2 class="text-5xl font-black leading-tight mb-6 italic">Join the<br/>Movement.</h2>
          <p class="text-indigo-100 text-lg mb-8 max-w-[200px]">Premium rides at your fingertips.</p>
          <div class="space-y-4">
            <div v-for="benefit in benefits" :key="benefit" class="flex items-center gap-3">
              <UIcon name="i-heroicons-check-circle" class="w-6 h-6 text-white" />
              <span class="text-sm font-bold text-indigo-50">{{ benefit }}</span>
            </div>
          </div>
        </div>
        <div class="absolute inset-0 opacity-10 bg-[radial-gradient(#fff_1px,transparent_1px)] [background-size:20px_20px]"></div>
      </div>

      <!-- Right: Form -->
      <div class="md:col-span-3 p-12 md:p-16">
        <div class="mb-10">
          <h1 class="text-4xl font-black text-slate-900 mb-2 tracking-tight">Create Account</h1>
          <p class="text-slate-400 font-medium text-sm">Experience the future of mobility.</p>
        </div>

        <form class="space-y-6" @submit.prevent="handleSignup">
          <div class="grid sm:grid-cols-2 gap-6">
            <UFormGroup label="Full Name" name="name" :error="errors.name">
              <UInput v-model="name" placeholder="Your full name" size="lg" icon="i-heroicons-user" />
            </UFormGroup>
            <UFormGroup label="Email" name="email" :error="errors.email">
              <UInput v-model="email" type="email" placeholder="john@example.com" size="lg" icon="i-heroicons-envelope" />
            </UFormGroup>
          </div>

          <UFormGroup label="Password" name="password" :error="errors.password">
            <UInput v-model="password" type="password" placeholder="Min. 6 characters" size="lg" icon="i-heroicons-lock-closed" />
          </UFormGroup>

          <UFormGroup label="I want to join as a..." :error="errors.role">
            <div class="grid grid-cols-2 gap-4 mt-2">
              <div v-for="r in ['rider', 'driver']" :key="r"
                   @click="role = r"
                   :class="['cursor-pointer p-4 rounded-2xl border-2 transition-all flex flex-col items-center gap-2', 
                            role === r ? 'border-indigo-600 bg-indigo-50 shadow-sm' : 'border-slate-100 bg-slate-50 hover:border-slate-200']">
                <UIcon :name="r === 'rider' ? 'i-heroicons-user' : 'i-heroicons-truck'" 
                       :class="['w-8 h-8 transition-colors', role === r ? 'text-indigo-600' : 'text-slate-400']" />
                <span :class="['text-xs font-black uppercase tracking-widest', role === r ? 'text-indigo-700' : 'text-slate-400']">{{ r }}</span>
              </div>
            </div>
          </UFormGroup>

          <div class="py-2">
            <UCheckbox v-model="terms" :error="errors.terms" 
                       label="I agree to the Terms of Service and Privacy Policy." />
            <small v-if="errors.terms" class="text-rose-500 text-xs font-bold mt-1 block">{{ errors.terms }}</small>
          </div>

          <UButton type="submit" :loading="loading" block size="xl"
                   class="bg-indigo-600 hover:bg-indigo-700 text-white font-black rounded-2xl shadow-xl shadow-indigo-100 py-4">
            Get Started
          </UButton>

          <div class="text-center pt-4">
            <p class="text-sm font-bold text-slate-500">
              Already a member? 
              <NuxtLink to="/login" class="text-slate-900 hover:text-indigo-600 underline underline-offset-4 ml-1">Sign in here</NuxtLink>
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

const name = ref('');
const email = ref('');
const password = ref('');
const role = ref('rider');
const terms = ref(false);
const authStore = useAuthStore();
const loading = ref(false);
const toast = useToast();

const benefits = ['Zero commission for 1 month', 'Real-time GPS tracking', 'Secure digital payments', '24/7 Priority support'];

const errors = reactive({ name: '', email: '', password: '', terms: '' });

const validate = () => {
  let v = true;
  errors.name = ''; errors.email = ''; errors.password = ''; errors.terms = '';
  
  if (!name.value) { errors.name = 'Full name is required'; v = false; }
  if (!email.value || !email.value.includes('@')) { errors.email = 'Valid email is required'; v = false; }
  if (password.value.length < 6) { errors.password = 'Min. 6 characters required'; v = false; }
  if (!terms.value) { errors.terms = 'Agreement required'; v = false; }
  return v;
};

const handleSignup = async () => {
  if (!validate()) return;
  loading.value = true;
  try {
    await authStore.signup({
      email: email.value,
      password: password.value,
      full_name: name.value,
      role: role.value
    });
    
    toast.add({ 
      title: 'Welcome to RideFlow!',
      description: 'Your account has been created successfully.',
      icon: 'i-heroicons-check-circle-20-solid',
      color: 'green'
    });
    
    setTimeout(() => navigateTo('/login'), 1500);
  } catch (error) {
    toast.add({ 
      title: 'Account Creation Failed',
      description: error.data?.detail || 'This email might already be registered.',
      icon: 'i-heroicons-exclamation-circle-20-solid',
      color: 'red'
    });
  } finally {
    loading.value = false;
  }
};
</script>
