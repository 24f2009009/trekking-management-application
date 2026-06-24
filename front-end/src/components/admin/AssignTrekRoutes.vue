<template>
    <div class="row align-items-start fade-in">
        
        <div :class="showStaffs ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                
                <div class="card-header bg-white border-bottom p-4 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h4 class="text-success fw-bold mb-0">
                        Assign Staff to Routes
                    </h4>
                    <span class="badge bg-success-subtle text-success rounded-pill px-3 py-2">
                        {{ routes.length }} Active Routes
                    </span>
                </div>

                <div class="card-body p-0">
                    
                    <div v-if="routes.length === 0" class="p-5 text-center text-muted">
                        <div class="fs-2 mb-2">🏔️</div>
                        <p class="mb-0">No active trek routes available.</p>
                    </div>

                    <div class="list-group list-group-flush rounded-bottom-4">
                        
                        <div v-for="route in routes" :key="route.route_id" 
                             class="list-group-item p-4 route-item"
                             :class="{ 'bg-light border-start border-4 border-success': form.route_id === route.route_id }">
                            
                            <div class="d-flex justify-content-between align-items-start flex-column flex-sm-row gap-3">
                                <div class="w-100">
                                    <div class="d-flex justify-content-between align-items-center mb-1">
                                        <h5 class="fw-bold mb-0 text-dark">{{ route.name }}</h5>
                                        <span class="badge rounded-pill small" :class="route.assigned_to > 0 ? 'bg-primary' : 'bg-warning text-dark'">
                                            👥 {{ route.assigned_to }} Staff Assigned
                                        </span>
                                    </div>
                                    
                                    <p class="text-muted small mb-2">
                                        📍 {{ route.location }} (Route ID: {{ route.route_id }})
                                    </p>
                                    
                                    <div class="d-flex flex-wrap gap-2 mb-2">
                                        <span class="badge" :class="difficultyBadge(route.difficulty)">{{ route.difficulty }}</span>
                                        <span class="badge bg-light text-dark border">{{ route.total_hours }} hrs</span>
                                        <span class="badge bg-light text-dark border">{{ route.total_kms }} km</span>
                                    </div>
                                    
                                    <p class="mb-0 text-secondary small line-clamp">{{ route.description }}</p>
                                </div>
                                
                                <div class="ms-sm-3 mt-2 mt-sm-0 align-self-sm-center text-end">
                                    <button @click="selectStaff(route.route_id)" 
                                            class="btn rounded-pill fw-bold px-4 text-nowrap shadow-sm"
                                            :class="form.route_id === route.route_id && showStaffs ? 'btn-success' : 'btn-outline-success'">
                                        {{ form.route_id === route.route_id && showStaffs ? 'Assigning...' : 'Assign Staff' }}
                                    </button>
                                </div>
                            </div>
                        </div>

                    </div>
                </div>
            </div>
        </div>

        <div v-if="showStaffs" class="col-lg-5 mb-4 detail-panel">
            
            <div class="card border-0 green-shadow rounded-4 sticky-top" style="top: 20px;">
                
                <div class="card-header bg-white border-bottom p-3 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h5 class="text-success fw-bold mb-0">Select Staff Member</h5>
                    <button type="button" class="btn-close" aria-label="Close panel" @click="closePanel"></button>
                </div>
                
                <div class="card-body p-4">
                    <AssignStaff @staff-selected="assignStaff" :route_id="form.route_id" :key="form.route_id"></AssignStaff>
                </div>

            </div>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import AssignStaff from './AssignStaff.vue';
    import { useAdminStore } from '@/stores/adminStore.js';
    
    let form = ref({
        staff_id:null,
        route_id:null
    })

    let routes = ref([]);

    let showStaffs = ref(false);

    function selectStaff(id){
        form.value.route_id = id;
        showStaffs.value = true;
    }

    function closePanel() {
        showStaffs.value = false;
        form.value.route_id = null;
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
    
    async function assignStaff(id){
        form.value.staff_id = id;
        try{
            const token = adminStore.token;
            const res = await axios.post("http://localhost:5001/api/admin/assign-treks",form.value,{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.msg);
            closePanel();
            fetchRoutes();
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }
    
    async function fetchRoutes(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/trek-routes/active",{
                headers:{Authorization:`Bearer ${token}`}
            });
            routes.value = res.data.data;
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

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

/* this does not do anything, fix this */
.detail-panel {
    animation: slideInRight 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

/* this does nothing as well, fix this */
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

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>