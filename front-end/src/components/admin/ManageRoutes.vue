<template>
    <div class="row align-items-start fade-in">
        
        <div :class="toUpdate ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                
                <div class="card-header bg-white border-bottom p-4 rounded-top-4">
                    <div class="d-flex justify-content-between align-items-center mb-3">
                        <h4 class="text-success fw-bold mb-0">
                            Route Directory
                        </h4>
                        <span class="badge bg-success-subtle text-success rounded-pill px-3 py-2">
                            {{ routes.length }} Total
                        </span>
                    </div>
                    
                    <form @submit.prevent="filterRoutes" class="row g-2 bg-light p-3 rounded-3 border">
                        <div class="col-sm-6 col-md-3">
                            <input type="number" class="form-control form-control-sm border-0" placeholder="Route ID" v-model="filterKeys.id">
                        </div>
                        <div class="col-sm-6 col-md-4">
                            <input type="text" class="form-control form-control-sm border-0" placeholder="Route Name" v-model="filterKeys.name">
                        </div>
                        <div class="col-sm-8 col-md-3">
                            <select class="form-select form-select-sm border-0" v-model="filterKeys.difficulty">
                                <option value="">All Difficulties</option>
                                <option value="easy">Easy</option>
                                <option value="moderate">Moderate</option>
                                <option value="hard">Hard</option>
                            </select>
                        </div>
                        <div class="col-sm-4 col-md-2">
                            <button type="submit" class="btn btn-dark btn-sm w-100 fw-bold">Filter</button>
                        </div>
                    </form>
                </div>

                <div class="card-body p-0">
                    
                    <div v-if="filteredRoutes.length === 0" class="p-5 text-center text-muted">
                        <div class="fs-2 mb-2">🔍</div>
                        <p class="mb-0">No routes found matching your filters.</p>
                        <button class="btn btn-link btn-sm text-success" @click="resetFilters">Clear Filters</button>
                    </div>

                    <div class="list-group list-group-flush rounded-bottom-4 max-height-scroll">
                        
                        <div v-for="r in filteredRoutes" :key="r.route_id" 
                             class="list-group-item p-4 route-item"
                             :class="{ 'bg-light border-start border-4 border-success': toUpdate && route.route_id === r.route_id }">
                            
                            <div class="d-flex justify-content-between align-items-start flex-column flex-sm-row gap-3">
                                <div class="w-100">
                                    <div class="d-flex justify-content-between align-items-center mb-1">
                                        <h5 class="fw-bold mb-0 text-dark">{{ r.name }}</h5>
                                        <span class="badge bg-light text-secondary border small">Route ID: {{ r.route_id }}</span>
                                    </div>
                                    
                                    <p class="text-muted small mb-2">📍 {{ r.location }}</p>
                                    
                                    <div class="d-flex flex-wrap gap-2 mb-2">
                                        <span class="badge" :class="difficultyBadge(r.difficulty)">{{ r.difficulty }}</span>
                                        <span class="badge bg-light text-dark border">{{ r.total_hours }} hrs</span>
                                        <span class="badge bg-light text-dark border">{{ r.total_kms }} km</span>
                                        <span class="badge" :class="r.assigned_to > 0 ? 'bg-primary' : 'bg-warning text-dark'">
                                            👥 {{ r.assigned_to }} Staff
                                        </span>
                                    </div>
                                    
                                    <p class="mb-0 text-secondary small line-clamp">{{ r.description }}</p>
                                </div>
                                
                                <div class="ms-sm-3 mt-2 mt-sm-0 align-self-sm-center text-end">
                                    <button @click="updateRoute(r)" 
                                            class="btn btn-sm rounded-pill fw-bold px-4 text-nowrap shadow-sm"
                                            :class="toUpdate && route.route_id === r.route_id ? 'btn-success' : 'btn-outline-secondary'">
                                        {{ toUpdate && route.route_id === r.route_id ? 'Editing...' : 'Edit Details' }}
                                    </button>
                                </div>
                            </div>
                        </div>

                    </div>
                </div>
            </div>
        </div>

        <div v-if="toUpdate" class="col-lg-5 mb-4 detail-panel">
            
            <div class="card border-0 green-shadow rounded-4 sticky-top" style="top: 20px;">
                
                <div class="card-header bg-white border-bottom p-3 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h5 class="text-success fw-bold mb-0">Modify Route Info</h5>
                    <button type="button" class="btn-close" aria-label="Close panel" @click="closePanel"></button>
                </div>
                
                <div class="card-body p-4">
                    <UpdateTrekRoute :route="route" :key="route.route_id" @route-updated="handleRouteUpdated"></UpdateTrekRoute>
                </div>

            </div>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import UpdateTrekRoute from './UpdateTrekRoute.vue';
    import { useAdminStore } from '@/stores/adminStore.js';

    const toUpdate = ref(false);

    const route = ref({});

    const routes = ref([]);
    const filteredRoutes = ref([]);
    const filterKeys = ref({
        name:"",
        id:null,
        difficulty:""
    });

     function updateRoute(r){
        toUpdate.value = true;
        route.value = r;
    }

    function closePanel() {
        toUpdate.value = false;
        route.value = {};
    }

    function handleRouteUpdated() {
        closePanel();
        fetchRoutes();
    }

    function resetFilters() {
        filterKeys.value = { name: "", id: null, difficulty: "" };
        filteredRoutes.value = routes.value;
    }

    function filterRoutes(){
        const name = filterKeys.value.name.trim().toLowerCase();
        const id = filterKeys.value.id;
        const difficulty = filterKeys.value.difficulty.trim().toLowerCase();

        const hasName = name !== "";
        const hasId = id !== "" && id !== null;
        const hasDifficulty = difficulty !== "";

        filteredRoutes.value = routes.value.filter((r) => {

            const matchName = !hasName
                || r.name.toLowerCase().includes(name);

            const matchId = !hasId 
                || r.route_id === id;
            
            const matchDifficutly = !hasDifficulty
                || r.difficulty.toLowerCase().includes(difficulty);

            
            return matchName && matchId && matchDifficutly;
        })
    }

    function difficultyBadge(diff) {
        if(!diff) return 'text-bg-secondary';
        const d = diff.toLowerCase();
        if (d.includes('easy')) return 'text-bg-success';
        if (d.includes('moderate')) return 'text-bg-warning';
        if (d.includes('hard') || d.includes('difficult')) return 'text-bg-danger';
        return 'text-bg-primary';
    }

    const adminStore = useAdminStore();
    
    async function fetchRoutes(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/trek-routes/all",{
                headers:{Authorization:`Bearer ${token}`}
            });
            routes.value = res.data.data;
            filteredRoutes.value = res.data.data;
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchRoutes,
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

/* does not work for now */
.detail-panel {
    animation: slideInRight 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

/* does not work for now */
@keyframes slideInRight {
    from { opacity: 0; transform: translateX(20px); }
    to { opacity: 1; transform: translateX(0); }
}

.route-item {
    transition: background-color 0.2s ease, border-left-color 0.2s ease;
}

.route-item:hover {
    background-color: #fcfcfc; 
}

.line-clamp {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    line-clamp: 2;
    -webkit-box-orient: vertical;  
    overflow: hidden;
}

.max-height-scroll {
    max-height: 70vh;
    overflow-y: auto;
}

.max-height-scroll::-webkit-scrollbar {
    width: 6px;
}
.max-height-scroll::-webkit-scrollbar-track {
    background: #f1f1f1; 
}
.max-height-scroll::-webkit-scrollbar-thumb {
    background: #c1c1c1; 
    border-radius: 4px;
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>