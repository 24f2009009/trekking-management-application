<template>
    <div class="row align-items-start fade-in mb-4">
        
        <div :class="seeBooking ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                
                <div class="card-header bg-white border-bottom p-4 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h4 class="text-success fw-bold mb-0">
                        Trek History Archive
                    </h4>
                    <span class="badge bg-secondary rounded-pill px-3 py-2">
                        {{ treks.length }} Archived Records
                    </span>
                </div>

                <div class="card-body p-0">
                    
                    <div v-if="treks.length === 0" class="p-5 text-center text-muted">
                        <div class="fs-2 mb-2">📭</div>
                        <p class="mb-0">The archive is empty. No completed or closed treks found.</p>
                    </div>

                    <div class="list-group list-group-flush rounded-bottom-4 max-height-scroll">
                        
                        <div v-for="trek in treks" :key="trek.trek_id" 
                             class="list-group-item p-4 history-item"
                             :class="{ 'bg-light border-start border-4 border-success': trek_id === trek.trek_id && seeBooking }">
                            
                            <div class="d-flex justify-content-between align-items-start flex-column flex-sm-row gap-3">
                                
                                <div class="w-100">
                                    <div class="d-flex align-items-center gap-2 mb-1">
                                        <h5 class="fw-bold mb-0 text-dark">{{ trek.name }}</h5>
                                        <span class="badge rounded-pill px-2 py-1" :class="statusBadgeClass(trek.status)">
                                            {{ trek.status.toUpperCase() }}
                                        </span>
                                    </div>
                                    <p class="text-muted small mb-2">📍 {{ trek.location }} <span class="ms-2 badge bg-light text-secondary border">Trek ID: {{ trek.trek_id }}</span></p>
                                    
                                    <div class="d-flex flex-wrap gap-2 mb-3">
                                        <span class="badge" :class="difficultyBadge(trek.difficulty)">{{ trek.difficulty }}</span>
                                        <span class="badge bg-light text-dark border">{{ trek.total_hours }} hrs</span>
                                        <span class="badge bg-light text-dark border">{{ trek.max_slots }} Slots</span>
                                        <span class="badge bg-success-subtle text-success border border-success-subtle">₹{{ trek.total_cost }}</span>
                                    </div>
                                    
                                    <div class="bg-white rounded-3 p-2 border">
                                        <p class="text-muted small fw-bold mb-1 text-uppercase" style="font-size: 0.65rem;">Managed By</p>
                                        <div class="d-flex flex-wrap align-items-center gap-2 small">
                                            <span class="fw-bold text-dark">{{ trek.creator_name }}</span>
                                            <span class="text-muted">|</span>
                                            <a :href="'mailto:' + trek.creator_email" class="text-decoration-none text-secondary hover-success">✉️ {{ trek.creator_email }}</a>
                                            <span class="text-muted d-none d-md-inline">|</span>
                                            <a :href="'tel:' + trek.creator_phone" class="text-decoration-none text-secondary hover-success">📞 {{ trek.creator_phone }}</a>
                                        </div>
                                    </div>
                                </div>
                                
                                <div class="ms-sm-3 mt-2 mt-sm-0 align-self-sm-center text-end">
                                    <button @click="Bookings(trek.trek_id)" 
                                            class="btn btn-sm rounded-pill fw-bold px-4 text-nowrap shadow-sm"
                                            :class="trek_id === trek.trek_id && seeBooking ? 'btn-success' : 'btn-outline-secondary'">
                                        {{ trek_id === trek.trek_id && seeBooking ? 'Viewing...' : 'Historical Roster' }}
                                    </button>
                                </div>

                            </div>
                        </div>

                    </div>
                </div>
            </div>
        </div>

        <div v-if="seeBooking" class="col-lg-5 mb-4 detail-panel">
            
            <div class="card border-0 green-shadow rounded-4 sticky-top" style="top: 20px;">
                
                <div class="card-header bg-white border-bottom p-3 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h5 class="text-success fw-bold mb-0">Historical Roster</h5>
                    <button type="button" class="btn-close" aria-label="Close panel" @click="closePanel"></button>
                </div>
                
                <div class="card-body p-4">
                    <SeeBookings :trek_id="trek_id" :key="trek_id"></SeeBookings>
                </div>

            </div>
        </div>
    </div>
</template>


<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import SeeBookings from './SeeBookings.vue';
    import { useAdminStore } from '@/stores/adminStore.js';


    const treks = ref([]);
    const seeBooking = ref(false);
    const trek_id = ref(null);

    function Bookings(id){
        trek_id.value = id;
        seeBooking.value = true;
    }

    function closePanel() {
        seeBooking.value = false;
        trek_id.value = null;
    }

    // UI Helpers
    function difficultyBadge(diff) {
        if(!diff) return 'text-bg-secondary';
        const d = diff.toLowerCase();
        if (d.includes('easy')) return 'text-bg-success';
        if (d.includes('moderate')) return 'text-bg-warning';
        if (d.includes('hard') || d.includes('difficult')) return 'text-bg-danger';
        return 'text-bg-primary';
    }

    function statusBadgeClass(status) {
        if (!status) return 'bg-secondary';
        const s = status.toLowerCase();
        if (s === 'completed') return 'text-bg-dark'; // Dark/Black for successfully finished
        if (s === 'closed') return 'text-bg-danger';  // Red for cancelled/rejected
        return 'text-bg-secondary';
    }

    const adminStore = useAdminStore();
    
    async function fetchTreks(){
        try{
            const token = adminStore.token;
            const res  = await axios.get("http://localhost:5001/api/admin/treks/closed,completed",{
                headers:{Authorization:`Bearer ${token}`}
            });
            treks.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchTreks,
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
    from { opacity: 0; transform: translateX(20px); }
    to { opacity: 1; transform: translateX(0); }
}

.history-item {
    transition: background-color 0.2s ease, border-left-color 0.2s ease;
}

.history-item:hover {
    background-color: #fcfcfc; 
}

.hover-success:hover {
    color: #198754 !important;
}

.max-height-scroll {
    max-height: 75vh;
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
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>