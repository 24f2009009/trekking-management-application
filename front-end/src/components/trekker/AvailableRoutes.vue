<template>
    <div class="row align-items-start fade-in">
        <div :class="toBookTrek ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                
                <div class="card-header bg-white border-bottom p-4 rounded-top-4">
                    <h4 class="text-success fw-bold mb-3">Available Routes</h4>
                    
                    <form @submit.prevent="filterRoutes" class="row g-2 align-items-center">
                        <div class="col-md-3">
                            <input type="text" class="form-control form-control-sm" placeholder="Route name" v-model="filterKeys.name">
                        </div>
                        <div class="col-md-3">
                            <input type="number" class="form-control form-control-sm" placeholder="Max Hours" v-model="filterKeys.total_hours">
                        </div>
                        <div class="col-md-3">
                            <input type="text" class="form-control form-control-sm" placeholder="Difficulty" v-model="filterKeys.difficulty">
                        </div>
                        <div class="col-md-3">
                            <button type="submit" class="btn btn-success btn-sm w-100 rounded-pill fw-bold">Filter</button>
                        </div>
                    </form>
                </div>

                <div class="card-body p-0">
                    <div class="list-group list-group-flush rounded-bottom-4">
                        
                        <div v-for="route in filteredRoutes" :key="route.route_id" 
                             class="list-group-item p-4 route-item"
                             :class="{ 'bg-light border-start border-4 border-success': route_id === route.route_id }">
                            
                            <div class="d-flex justify-content-between align-items-start">
                                <div>
                                    <h5 class="fw-bold mb-1 text-dark">{{ route.name }}</h5>
                                    
                                    <p class="text-muted small mb-2">
                                        📍 {{ route.location }}
                                    </p>
                                    
                                    <div class="d-flex gap-2 mb-2">
                                        <span class="badge text-bg-success" :class="difficultyBadge(route.difficulty)">{{ route.difficulty }}</span>
                                        <span class="badge bg-light text-dark border">{{ route.total_hours }} hrs</span>
                                        <span class="badge bg-light text-dark border">{{ route.total_kms }} km</span>
                                    </div>
                                    
                                    <p class="mb-0 text-secondary small">{{ route.description }}</p>
                                </div>
                                
                                <div class="ms-3">
                                    <button @click="BookTrek(route.route_id)" 
                                            class="btn rounded-pill btn-sm fw-bold px-3"
                                            :class="route_id === route.route_id ? 'btn-success' : 'btn-outline-success'">
                                        {{ route_id === route.route_id && toBookTrek ? 'Viewing' : 'Browse' }}
                                    </button>
                                </div>
                            </div>
                        </div>

                        <div v-if="filteredRoutes.length === 0" class="p-5 text-center text-muted">
                            No routes found matching your filters.
                        </div>

                    </div>
                </div>
            </div>
        </div>

        <div v-if="toBookTrek" class="col-lg-5 mb-4 detail-panel">
            
            <div class="card border-0 green-shadow rounded-4 sticky-top" style="top: 20px;">
                
                <div class="card-header bg-white border-bottom p-3 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h5 class="text-success fw-bold mb-0">Book This Trek</h5>
                    <button type="button" class="btn-close" aria-label="Close" @click="closePanel"></button>
                </div>
                
                <div class="card-body p-4">
                    <BookTreks :route_id="route_id" :key="route_id" @booking-done="closePanel"></BookTreks>
                </div>

            </div>
        </div>
    </div>
</template>


<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import BookTreks from './BookTreks.vue';
    import { useTrekkerStore } from '@/stores/trekkerStore.js';

    const allRoutes = ref([]);
    const filteredRoutes = ref([]);
    const route_id = ref(null);
    const toBookTrek = ref(false);

    const filterKeys = ref({
        name:"",
        total_hours:null,
        difficulty:""
    });

    function filterRoutes(){
        const name = filterKeys.value.name.trim().toLowerCase();
        const total_hours = filterKeys.value.total_hours;
        const difficulty = filterKeys.value.difficulty.trim().toLowerCase();

        const hasName = name !== "";
        const hasHours = total_hours !== null && total_hours !== "";
        const hasDifficulty = difficulty !== ""

        filteredRoutes.value = allRoutes.value.filter((r) => {
            const matchName = 
                !hasName || r.name.toLowerCase().includes(name);
            
            const matchHours = 
                !hasHours || r.total_hours <= total_hours
            
            const matchDifficulty = 
                !hasDifficulty || r.difficulty.toLowerCase().includes(difficulty);
            
            return matchName && matchHours && matchDifficulty;
        })
    }
    
    function BookTrek(id){
        route_id.value = id;
        toBookTrek.value = true;
    }

    function closePanel() {
        toBookTrek.value = false;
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

    const trekkerStore = useTrekkerStore();

    async function fetchRoutes(){
        try{
            const token = trekkerStore.token;
            const res = await axios.get("http://localhost:5001/api/trekker/trek-routes",{
                headers:{Authorization:`Bearer ${token}`}
            });
            allRoutes.value = res.data.data;
            filteredRoutes.value = res.data.data;
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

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
.green-shadow:hover {
    box-shadow: 0 1rem 2rem rgba(25, 135, 84, 0.2) !important;
    transform: translateY(-2px); 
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
    transition: background-color 0.2s ease;
}
.route-item:hover {
    background-color: #f8f9fa; 
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>