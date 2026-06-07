<template>
  <div class="max-w-7xl mx-auto py-12 px-6">
    <div class="flex items-center justify-between mb-12">
      <div>
        <h1 class="text-4xl font-black text-slate-900 tracking-tight">System Analytics</h1>
        <p class="text-slate-500 font-medium mt-1">Real-time overview of RideFlow performance.</p>
      </div>
      <div class="flex gap-4">
        <Button label="Refresh Stats" icon="pi pi-refresh" severity="secondary" rounded @click="fetchStats" />
      </div>
    </div>

    <!-- Stats Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
      <div v-for="card in statCards" :key="card.label" 
           class="bg-white p-8 rounded-[32px] border border-slate-100 shadow-xl shadow-slate-100/50">
        <div :class="['w-12 h-12 rounded-2xl flex items-center justify-center mb-6', card.iconBg]">
          <i :class="['pi text-xl', card.icon, card.iconColor]"></i>
        </div>
        <p class="text-sm font-bold text-slate-400 uppercase tracking-widest mb-1">{{ card.label }}</p>
        <p class="text-3xl font-black text-slate-900">{{ card.value }}</p>
      </div>
    </div>

    <!-- Recent Rides Table -->
    <div class="bg-white rounded-[40px] border border-slate-100 shadow-2xl shadow-slate-100/50 overflow-hidden">
      <div class="p-8 border-b border-slate-50">
        <h3 class="text-xl font-black text-slate-900">Recent Global Activity</h3>
      </div>
      <DataTable :value="rides" class="p-datatable-sm">
        <Column field="id" header="ID"></Column>
        <Column field="status" header="Status">
          <template #body="slotProps">
            <Tag :value="slotProps.data.status" :severity="getStatusSeverity(slotProps.data.status)" />
          </template>
        </Column>
        <Column field="fare" header="Fare">
          <template #body="slotProps">
            <span class="font-bold text-slate-900">₹{{ slotProps.data.fare }}</span>
          </template>
        </Column>
        <Column field="created_at" header="Date"></Column>
      </DataTable>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import DataTable from 'primevue/datatable';
import Column from 'primevue/column';
import Tag from 'primevue/tag';
import Button from 'primevue/button';

definePageMeta({
  middleware: 'auth'
});

const stats = ref({ total_users: 0, total_rides: 0, total_revenue: 0 });
const rides = ref([]);

const statCards = computed(() => [
  { label: 'Total Users', value: stats.value.total_users, icon: 'pi-users', iconBg: 'bg-indigo-50', iconColor: 'text-indigo-600' },
  { label: 'Total Rides', value: stats.value.total_rides, icon: 'pi-car', iconBg: 'bg-emerald-50', iconColor: 'text-emerald-600' },
  { label: 'Total Revenue', value: `₹${stats.value.total_revenue}`, icon: 'pi-wallet', iconBg: 'bg-amber-50', iconColor: 'text-amber-600' },
  { label: 'System Health', value: '100%', icon: 'pi-heart-fill', iconBg: 'bg-rose-50', iconColor: 'text-rose-600' }
]);

const fetchStats = async () => {
  try {
    // const data = await $fetch('/api/v1/admin/stats', { headers: { ... } });
    // stats.value = data;
    stats.value = { total_users: 1250, total_rides: 8420, total_revenue: 252600 };
  } catch (e) {}
};

const getStatusSeverity = (s) => {
  switch(s) {
    case 'COMPLETED': return 'success';
    case 'CANCELLED': return 'danger';
    default: return 'info';
  }
}

onMounted(fetchStats);
</script>
