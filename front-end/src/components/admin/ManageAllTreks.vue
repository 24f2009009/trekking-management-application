<template>
    <div class="row align-items-start fade-in mb-4">
        
        <div :class="seeBooking ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                
                <div class="card-header bg-white border-bottom-0 p-4 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h4 class="text-success fw-bold mb-0">
                        Treks Ledger
                    </h4>
                    <span class="badge bg-success-subtle text-success rounded-pill px-3 py-2">
                        {{ filteredTreks.length }} {{ currentTab.toUpperCase() }}
                    </span>
                </div>

                <div class="bg-light p-3 border-bottom border-top d-flex gap-2 overflow-x-auto filter-bar">
                    <button v-for="tab in availableTabs" :key="tab"
                            @click="switchTab(tab)"
                            class="btn btn-sm rounded-pill fw-bold px-4 text-nowrap transition-btn"
                            :class="currentTab === tab ? 'btn-success shadow-sm' : 'btn-outline-secondary'">
                        {{ tab.toUpperCase() }}
                    </button>
                </div>

                <form @submit.prevent="filterTreks" class="row g-2 bg-white p-3 border-bottom align-items-center m-0">
                    <div class="col-sm-6 col-md-4">
                        <input type="number" class="form-control form-control-sm bg-light border-0" placeholder="Filter by Trek ID" v-model.number="filterKeys.id">
                    </div>
                    <div class="col-sm-6 col-md-6">
                        <input type="text" class="form-control form-control-sm bg-light border-0" placeholder="Filter by Route Name" v-model="filterKeys.name">
                    </div>
                    <div class="col-12 col-md-2">
                        <button type="submit" class="btn btn-dark btn-sm w-100 fw-bold">Search</button>
                    </div>
                </form>

                <div class="card-body p-0">
                    
                    <div v-if="filteredTreks.length === 0" class="p-5 text-center text-muted">
                        <div class="fs-2 mb-2">📭</div>
                        <p class="mb-0">No treks found in the <strong>{{ currentTab.toUpperCase() }}</strong> category.</p>
                        <button v-if="filterKeys.id || filterKeys.name" class="btn btn-link btn-sm text-success mt-2" @click="resetFilters">Clear Search Filters</button>
                    </div>

                    <div class="list-group list-group-flush rounded-bottom-4 max-height-scroll">
                        
                        <div v-for="trek in filteredTreks" :key="trek.trek_id" 
                             class="list-group-item p-4 trek-item"
                             :class="{ 'bg-light border-start border-4 border-success': trek_id === trek.trek_id && seeBooking }">
                            
                            <div class="d-flex justify-content-between align-items-start flex-column flex-sm-row gap-3 mb-3">
                                
                                <div class="w-100">
                                    <div class="d-flex align-items-center gap-2 mb-1">
                                        <h5 class="fw-bold mb-0 text-dark">{{ trek.name }}</h5>
                                        <span class="badge rounded-pill px-2 py-1" :class="statusBadgeClass(trek.status)">
                                            {{ trek.status.toUpperCase() }}
                                        </span>
                                    </div>
                                    <p class="text-muted small mb-2">📍 {{ trek.location }} <span class="ms-2 badge bg-light text-secondary border">Trek ID: {{ trek.trek_id }}</span></p>
                                    
                                    <div class="d-flex flex-wrap gap-2">
                                        <span class="badge" :class="difficultyBadge(trek.difficulty)">{{ trek.difficulty }}</span>
                                        <span class="badge bg-light text-dark border">{{ trek.total_hours }} hrs</span>
                                        <span class="badge bg-light text-dark border">{{ trek.max_slots }} Slots</span>
                                    </div>
                                </div>
                                
                                <div class="text-sm-end mt-2 mt-sm-0 align-self-sm-start">
                                    <h4 class="text-success fw-bold mb-0">₹{{ trek.total_cost }}</h4>
                                    <p class="text-muted small mb-0 text-nowrap">Per Trekker</p>
                                </div>
                            </div>

                            <div class="row g-2 mb-3 bg-light p-3 rounded-3 border">
                                <div class="col-sm-6">
                                    <p class="text-muted small fw-bold mb-1" style="font-size: 0.7rem;">DEPARTURE DATE</p>
                                    <p class="fw-bold small mb-0 text-dark">{{ formatDate(trek.start_date) }}</p>
                                </div>
                                <div class="col-sm-6">
                                    <p class="text-muted small fw-bold mb-1" style="font-size: 0.7rem;">RETURN DATE</p>
                                    <p class="fw-bold small mb-0 text-dark">{{ formatDate(trek.end_date) }}</p>
                                </div>
                            </div>
                            
                            <div class="d-flex flex-column flex-xl-row justify-content-between align-items-xl-end gap-3 pt-3 border-top">
                                
                                <div class="bg-white rounded-3 p-2 border">
                                    <p class="text-muted small fw-bold mb-1 text-uppercase" style="font-size: 0.65rem;">Managing Staff</p>
                                    <div class="d-flex flex-wrap align-items-center gap-2 small">
                                        <span class="fw-bold text-dark">🧑‍💼 {{ trek.creator_name }}</span>
                                        <span class="text-muted">|</span>
                                        <a :href="'mailto:' + trek.creator_email" class="text-decoration-none text-secondary hover-success">✉️ {{ trek.creator_email }}</a>
                                        <span class="text-muted d-none d-md-inline">|</span>
                                        <a :href="'tel:' + trek.creator_phone" class="text-decoration-none text-secondary hover-success">📞 {{ trek.creator_phone }}</a>
                                    </div>
                                </div>
                                
                                <div class="d-flex gap-2 align-self-start align-self-xl-end">
                                    
                                    <button v-if="['pending', 'approved', 'opened'].includes(trek.status)" 
                                            @click="commitEdit('closed', trek.trek_id)" 
                                            class="btn btn-sm btn-outline-danger rounded-pill px-3 fw-bold shadow-sm">
                                        Force Close
                                    </button>

                                    <button @click="Bookings(trek.trek_id)" 
                                            class="btn btn-sm rounded-pill fw-bold px-4 text-nowrap shadow-sm"
                                            :class="trek_id === trek.trek_id && seeBooking ? 'btn-success' : 'btn-outline-secondary'" v-if="trek.status != 'approved'">
                                        {{ trek_id === trek.trek_id && seeBooking ? 'Viewing...' : 'Roster' }}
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
                    <h5 class="text-success fw-bold mb-0">Trekker Roster</h5>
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
    import { ref, onMounted } from 'vue';
    import axios from 'axios';
    import SeeBookings from './SeeBookings.vue';
    import { useAdminStore } from '@/stores/adminStore';

    const treks = ref([]);
    const filteredTreks = ref([]);
    
    const seeBooking = ref(false);
    const trek_id = ref(null);

    const availableTabs = ['approved', 'opened', 'started', 'completed', 'closed'];
    const currentTab = ref('approved');

    const filterKeys = ref({
        id: null,
        name: ""
    });

    const adminStore = useAdminStore();

    function switchTab(tab) {
        currentTab.value = tab;
        closePanel(); 
        resetFilters(); 
        fetchTreks();
    }

    function Bookings(id){
        trek_id.value = id;
        seeBooking.value = true;
    }

    function closePanel() {
        seeBooking.value = false;
        trek_id.value = null;
    }

    function filterTreks() {
        const name = filterKeys.value.name.trim().toLowerCase();
        const id = filterKeys.value.id;

        const hasId = id != null && id !== "";
        const hasName = name !== "";

        filteredTreks.value = treks.value.filter((t) => {
            const matchId = !hasId || t.trek_id === id;
            const matchName = !hasName || t.name.toLowerCase().includes(name);
            return matchId && matchName;
        });
    }

    function resetFilters() {
        filterKeys.value = { id: null, name: "" };
        filteredTreks.value = treks.value;
    }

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
        if (s === 'pending') return 'text-bg-warning';
        if (s === 'approved') return 'text-bg-info';
        if (s === 'opened') return 'text-bg-primary';
        if (s === 'started') return 'text-bg-success';
        if (s === 'completed') return 'text-bg-dark';
        if (s === 'closed') return 'text-bg-danger';
        return 'text-bg-secondary';
    }

    const formatDate = (dateStr) => {
        return new Date(dateStr).toLocaleString("en-IN", {
            timeZone: "Asia/Kolkata",
            dateStyle: "medium",
            timeStyle: "short"
        });
    };

    async function fetchTreks(){
        try {
            const token = adminStore.token;
            const res = await axios.get(`http://localhost:5001/api/admin/treks/${currentTab.value}`, {
                headers:{ Authorization: `Bearer ${token}` }
            });
            treks.value = res.data.data;
            filteredTreks.value = res.data.data; 
            console.log(res.data.msg);
        }
        catch(e) {
            treks.value = [];
            filteredTreks.value = [];
            const errorMessage = e.response?.data?.msg || "";
            adminStore.handleAuthError(errorMessage);
            console.log(`${errorMessage}\n`, e);
        }
    }

    async function commitEdit(status, id){
        if (!confirm(`Are you sure you want to forcefully close Trek #${id}? This action restricts further bookings.`)) return;
        
        try {
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/treks", { trek_id: id, status: status }, {
                headers:{ Authorization: `Bearer ${token}` }
            });
            console.log(res.data.msg);
            
            fetchTreks();
        }
        catch(e) {
            const errorMessage = e.response?.data?.msg || "";
            adminStore.handleAuthError(errorMessage);
            console.log(`${errorMessage}\n`, e);
        }
    }

    onMounted(fetchTreks);
</script>

<style scoped>
.filter-bar {
    -ms-overflow-style: none;  
    scrollbar-width: none;  
}
.filter-bar::-webkit-scrollbar { 
    display: none; 
}

.transition-btn {
    transition: all 0.2s ease-in-out;
}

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

.trek-item {
    transition: background-color 0.2s ease, border-left-color 0.2s ease;
}

.trek-item:hover {
    background-color: #fcfcfc; 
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

.hover-success:hover {
    color: #198754 !important;
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>