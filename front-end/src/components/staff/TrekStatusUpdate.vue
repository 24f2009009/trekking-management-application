<template>
    <div class="row align-items-start fade-in">
        
        <div :class="isPanelOpen ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                <div class="card-header bg-white border-bottom p-4 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h4 class="text-success fw-bold mb-0">
                        <span class="me-2">📋</span> Trek Management
                    </h4>
                    <span class="badge bg-success-subtle text-success rounded-pill px-3 py-2">
                        {{ treks.length }} Treks
                    </span>
                </div>

                <div class="card-body p-0">
                    
                    <div v-if="treks.length === 0" class="p-5 text-center text-muted">
                        <div class="fs-2 mb-2">🏔️</div>
                        <p class="mb-0">No active treks found pending your action.</p>
                    </div>

                    <div class="list-group list-group-flush rounded-bottom-4">
                        
                        <div v-for="trek in treks" :key="trek.trek_id" 
                             class="list-group-item p-4 route-item"
                             :class="{ 'bg-light border-start border-4 border-success': trek_id === trek.trek_id }">
                            
                            <div class="d-flex justify-content-between align-items-start mb-3">
                                <div>
                                    <div class="d-flex align-items-center gap-2 mb-1">
                                        <h5 class="fw-bold mb-0 text-dark">{{ trek.name }}</h5>
                                        <span class="badge rounded-pill px-2 py-1" :class="statusBadgeClass(trek.status)">
                                            {{ trek.status.toUpperCase() }}
                                        </span>
                                    </div>
                                    <p class="text-muted small mb-2">📍 {{ trek.location }} (Trek ID: {{ trek.trek_id }})</p>
                                </div>
                                <div class="text-end">
                                    <h5 class="text-success fw-bold mb-0">₹{{ trek.total_cost }}</h5>
                                    <p class="text-muted small mb-0">Per Trekker</p>
                                </div>
                            </div>
                            
                            <div class="row g-2 mb-3 bg-white p-3 rounded-3 border">
                                <div class="col-sm-6">
                                    <p class="text-muted small mb-1">Schedule</p>
                                    <p class="fw-bold small mb-0">{{ trek.start_date }} <br>to {{ trek.end_date }}</p>
                                </div>
                                <div class="col-sm-6">
                                    <p class="text-muted small mb-1">Booking Status</p>
                                    <div class="d-flex align-items-center gap-2">
                                        <div class="progress flex-grow-1" style="height: 8px;">
                                            <div class="progress-bar bg-success" role="progressbar" 
                                                 :style="{ width: (trek.total_bookings / trek.max_slots * 100) + '%' }"></div>
                                        </div>
                                        <span class="fw-bold small">{{ trek.total_bookings }} / {{ trek.max_slots }}</span>
                                    </div>
                                </div>
                            </div>

                            <div class="d-flex flex-wrap justify-content-between align-items-center pt-2 border-top gap-2">
                                
                                <div class="d-flex gap-2">
                                    <button @click="openBookersList(trek.trek_id)" 
                                            class="btn btn-sm btn-outline-secondary fw-bold rounded-pill px-3">
                                        👥 Bookers
                                    </button>
                                    
                                    <button v-if="['pending', 'approved', 'opened'].includes(trek.status)" 
                                            @click="increaseSlots(trek.trek_id)" 
                                            class="btn btn-sm btn-outline-primary fw-bold rounded-pill px-3">
                                        ➕ Slots
                                    </button>
                                </div>

                                <div class="d-flex gap-2">
                                    <button v-if="['pending', 'approved', 'opened'].includes(trek.status)" 
                                            @click="updateTrekStatus(trek.trek_id, 'closed')" 
                                            class="btn btn-sm btn-outline-danger fw-bold rounded-pill px-3">
                                        Close
                                    </button>

                                    <button v-if="trek.status === 'approved'" 
                                            @click="updateTrekStatus(trek.trek_id, 'opened')" 
                                            class="btn btn-sm btn-info text-white fw-bold rounded-pill px-4 shadow-sm">
                                        Open Trek
                                    </button>

                                    <button v-if="trek.status === 'opened'" 
                                            @click="updateTrekStatus(trek.trek_id, 'started')" 
                                            class="btn btn-sm btn-success fw-bold rounded-pill px-4 shadow-sm">
                                        Start Trek
                                    </button>

                                    <button v-if="trek.status === 'started'" 
                                            @click="updateTrekStatus(trek.trek_id, 'completed')" 
                                            class="btn btn-sm btn-dark fw-bold rounded-pill px-4 shadow-sm">
                                        Complete
                                    </button>
                                </div>

                            </div>
                        </div>

                    </div>
                </div>
            </div>
        </div>

        <div v-if="isPanelOpen" class="col-lg-5 mb-4 detail-panel sticky-top">
            <div class="card border-0 green-shadow rounded-4" style="top: 20px;">
                
                <div class="card-header bg-white border-bottom p-3 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h5 class="text-success fw-bold mb-0">
                        {{ seeList ? 'Trekker Roster' : 'Modify Capacity' }}
                    </h5>
                    <button type="button" class="btn-close" aria-label="Close" @click="closePanel"></button>
                </div>
                
                <div class="card-body p-4">
                    <BookersList v-if="seeList" :trek_id="trek_id" :key="'list-'+trek_id"></BookersList>
                    <IncreaseTrekSlots v-else-if="toIncreaseSlots" :trek_id="trek_id" :key="'slots-'+trek_id" @slots-updated="handleSlotsUpdated"></IncreaseTrekSlots>
                </div>

            </div>
        </div>

    </div>
</template>

<script setup>
    import { ref,onMounted,computed } from 'vue';
    import axios from 'axios';
    import BookersList from './BookersList.vue';
    import IncreaseTrekSlots from './IncreaseTrekSlots.vue';
    import { useStaffStore } from '@/stores/staffStore.js';

    const treks = ref([]);
    const seeList = ref(false);
    const toIncreaseSlots = ref(false);
    const trek_id = ref(null);

    const isPanelOpen = computed(() => seeList.value || toIncreaseSlots.value);

    function increaseSlots(id){
        trek_id.value = id;
        toIncreaseSlots.value = true;
        seeList.value = false;
    }
    
    function openBookersList(id) {
        trek_id.value = id;
        seeList.value = true;
        toIncreaseSlots.value = false;
    }

    function closePanel() {
        seeList.value = false;
        toIncreaseSlots.value = false;
        trek_id.value = null;
    }

    function handleSlotsUpdated() {
        closePanel();
        fetchTreks();
    }

    function statusBadgeClass(status) {
        if (!status) return 'bg-secondary';
        const s = status.toLowerCase();
        if (s === 'pending') return 'text-bg-warning';
        if (s === 'approved') return 'text-bg-info';
        if (s === 'opened') return 'text-bg-primary';
        if (s === 'started') return 'text-bg-success';
        if (s === 'completed') return 'text-bg-dark';
        if (s === 'closed') return 'text-bg-danger';
        return 'text-bg-secondary';
    }

    const staffStore = useStaffStore();
    
    async function updateTrekStatus(id,status){
        try{
           const token = staffStore.token;
           const res = await axios.patch("http://localhost:5001/api/staff/treks",{
            "trek_id":id,
            "status":status
           },{
            headers:{Authorization:`Bearer ${token}`}
           });
           console.log(res.data.msg);
           fetchTreks();
        }   
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}`,e);
        }
    }
    
    async function fetchTreks(){
        try{
           const token = staffStore.token;
           const res = await axios.get("http://localhost:5001/api/staff/treks/all",{
            headers:{Authorization:`Bearer ${token}`}
           });
           treks.value = res.data.data;
           console.log(res.data.msg);
        }   
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}`,e);
        }
    }

    onMounted(
        fetchTreks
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

.route-item {
    transition: background-color 0.2s ease, border-left-color 0.2s ease;
}

.route-item:hover {
    background-color: #fcfcfc; 
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>