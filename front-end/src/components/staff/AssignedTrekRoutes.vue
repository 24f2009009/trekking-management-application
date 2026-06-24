<template>
    <div class="row align-items-start fade-in">
        
        <div :class="toPlanTrek ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                
                <div class="card-header bg-white border-bottom p-4 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h4 class="text-success fw-bold mb-0">
                        <span class="me-2">🗺️</span> Your Assigned Routes
                    </h4>
                    <span class="badge bg-success-subtle text-success rounded-pill px-3 py-2">
                        {{ routes.length }} Routes Total
                    </span>
                </div>

                <div class="card-body p-0">
                    
                    <div v-if="routes.length === 0" class="p-5 text-center text-muted">
                        <div class="fs-2 mb-2">🪹</div>
                        <p class="mb-0">You have no assigned trek routes right now.</p>
                    </div>

                    <div class="list-group list-group-flush rounded-bottom-4">
                        
                        <div v-for="route in routes" :key="route.route_id" 
                             class="list-group-item p-4 route-item"
                             :class="{ 'bg-light border-start border-4 border-success': route_id === route.route_id }">
                            
                            <div class="d-flex justify-content-between align-items-start flex-column flex-sm-row gap-3">
                                <div class="w-100">
                                    <div class="d-flex justify-content-between align-items-center mb-1">
                                        <h5 class="fw-bold mb-0 text-dark">{{ route.name }}</h5>
                                    </div>
                                    
                                    <p class="text-muted small mb-2">
                                        📍 {{ route.location }}
                                    </p>
                                    
                                    <div class="d-flex flex-wrap gap-2 mb-2">
                                        <span class="badge bg-light text-dark border">#{{route.route_id}}</span>
                                        <span class="badge" :class="difficultyBadge(route.difficulty)">{{ route.difficulty }}</span>
                                        <span class="badge bg-light text-dark border">{{ route.total_hours }} hrs</span>
                                        <span class="badge bg-light text-dark border">{{ route.total_kms }} km</span>
                                    </div>
                                    
                                    <p class="mb-0 text-secondary small line-clamp">{{ route.description }}</p>
                                </div>
                                
                                <div class="ms-sm-3 mt-2 mt-sm-0 align-self-sm-center">
                                    <button @click="planTrek(route.route_id)" 
                                            class="btn rounded-pill fw-bold px-4 text-nowrap shadow-sm"
                                            :class="route_id === route.route_id && toPlanTrek ? 'btn-success' : 'btn-outline-success'">
                                        {{ route_id === route.route_id && toPlanTrek ? 'Planning...' : 'Plan Trek' }}
                                    </button>
                                </div>
                            </div>
                        </div>

                    </div>
                </div>
            </div>
        </div>

        <div v-if="toPlanTrek" class="col-lg-5 mb-4 detail-panel">
            
            <div class="card border-0 green-shadow rounded-4 sticky-top" style="top: 20px;">
                
                <div class="card-header bg-white border-bottom p-3 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h5 class="text-success fw-bold mb-0">Plan New Trek</h5>
                    <button type="button" class="btn-close" aria-label="Close panel" @click="closePanel"></button>
                </div>
                
                <div class="card-body p-4">
                    <PlanTrek :route_id="route_id" :key="route_id" @trek-planned="closePanel"></PlanTrek>
                </div>

            </div>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import PlanTrek from './PlanTrek.vue';
    import { useStaffStore } from '@/stores/staffStore.js';

    let routes = ref([]);
    let toPlanTrek = ref(false);
    let route_id = ref(null);

    function planTrek(id){
        route_id.value = id,
        toPlanTrek.value = true;
    }

    function closePanel() {
        toPlanTrek.value = false;
        route_id.value = null;
    }

    function difficultyBadge(diff) {
        if(!diff) return 'text-bg-secondary';
        const d = diff.toLowerCase();
        if (d.includes('easy')) return 'text-bg-success';
        if (d.includes('moderate')) return 'text-bg-warning';
        if (d.includes('hard') || d.includes('difficult')) return 'text-bg-danger';
        return 'text-bg-primary';
    }

    const staffStore = useStaffStore();

    async function fetchRoutes(){
        try{
            const token = staffStore.token;
            const res = await axios.get("http://localhost:5001/api/staff/assigned-treks",{
                headers:{Authorization:`Bearer ${token}`}
            });
            routes.value = res.data.data
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchRoutes
    )
</script>

<style scoped>
.green-shadow {
    box-shadow: 0 0.5rem 1rem rgba(25, 135, 84, 0.15) !important;
    transition: box-shadow 0.3s ease-in-out, transform 0.3s ease-in-out;
}

.transition-col {
    transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.detail-panel {
    animation: slideInRight 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

@keyframes slideInRight {
    from {
        opacity: 0;
        transform: translateX(20px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

.route-item {
    transition: background-color 0.2s ease, border-left-color 0.2s ease;
}

.route-item:hover {
    background-color: #f8f9fa; 
}

.line-clamp {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    line-clamp: 2;
    -webkit-box-orient: vertical;  
    overflow: hidden;
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>