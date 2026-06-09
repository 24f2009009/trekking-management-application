<template>
    <div class="fade-in mb-4">
        
        <div class="card border-0 green-shadow rounded-4">
            
            <div class="card-header bg-white border-bottom p-4 rounded-top-4">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h4 class="text-success fw-bold mb-0">
                        All Treks Ledger
                    </h4>
                    <span class="badge bg-success-subtle text-success rounded-pill px-3 py-2">
                        {{ treks.length }} Total Records
                    </span>
                </div>
                
                <form @submit.prevent="filterTreks" class="row g-2 bg-light p-3 rounded-3 border align-items-center">
                    <div class="col-sm-6 col-md-4">
                        <input type="number" class="form-control form-control-sm border-0" placeholder="Filter by Trek ID" v-model.number="filterKeys.id">
                    </div>
                    <div class="col-sm-6 col-md-6">
                        <input type="text" class="form-control form-control-sm border-0" placeholder="Filter by Route Name" v-model="filterKeys.name">
                    </div>
                    <div class="col-12 col-md-2">
                        <button type="submit" class="btn btn-dark btn-sm w-100 fw-bold">Search</button>
                    </div>
                </form>
            </div>

            <div class="card-body p-0">
                
                <div v-if="filteredTreks.length === 0" class="p-5 text-center text-muted">
                    <div class="fs-2 mb-2">📭</div>
                    <p class="mb-0">No treks found matching your filters.</p>
                    <button class="btn btn-link btn-sm text-success mt-2" @click="resetFilters">Clear Filters</button>
                </div>

                <div class="list-group list-group-flush rounded-bottom-4 max-height-scroll">
                    
                    <div v-for="trek in filteredTreks" :key="trek.trek_id" class="list-group-item p-4 trek-item">
                        
                        <div class="d-flex justify-content-between align-items-start mb-3">
                            <div>
                                <div class="d-flex align-items-center gap-2 mb-1">
                                    <h5 class="fw-bold mb-0 text-dark">{{ trek.name }}</h5>
                                    <span class="badge rounded-pill px-2 py-1" :class="statusBadgeClass(trek.status)">
                                        {{ trek.status.toUpperCase() }}
                                    </span>
                                </div>
                                <p class="text-muted small mb-2">📍 {{ trek.location }} <span class="ms-2 badge bg-light text-secondary border">Trek ID: {{ trek.trek_id }}</span></p>
                                
                                <div class="d-flex gap-2">
                                    <span class="badge" :class="difficultyBadge(trek.difficulty)">{{ trek.difficulty }}</span>
                                    <span class="badge bg-light text-dark border">{{ trek.total_hours }} hrs</span>
                                </div>
                            </div>
                            
                            <div class="text-end">
                                <h4 class="text-success fw-bold mb-0">₹{{ trek.total_cost }}</h4>
                                <p class="text-muted small mb-0">{{ trek.max_slots }} Max Slots</p>
                            </div>
                        </div>
                        
                        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-end gap-3 mt-3 pt-3 border-top">
                            
                            <div>
                                <p class="text-muted small fw-bold mb-1 text-uppercase" style="font-size: 0.7rem;">Managing Staff</p>
                                <div class="d-flex align-items-center gap-2">
                                    <span class="fw-bold text-dark small">{{ trek.creator_name }}</span>
                                    <span class="text-muted mx-1">|</span>
                                    <a :href="'mailto:' + trek.creator_email" class="text-decoration-none text-secondary small hover-success">✉️ {{ trek.creator_email }}</a>
                                    <span class="text-muted mx-1">|</span>
                                    <a :href="'tel:' + trek.creator_phone" class="text-decoration-none text-secondary small hover-success">📞 {{ trek.creator_phone }}</a>
                                </div>
                            </div>
                            
                            <div v-if="['pending', 'approved', 'opened'].includes(trek.status)">
                                <button @click="commitEdit('closed', trek.trek_id)" 
                                        class="btn btn-sm btn-outline-danger rounded-pill px-4 fw-bold shadow-sm">
                                    Force Close Trek
                                </button>
                            </div>

                        </div>

                    </div>

                </div>
            </div>
        </div>
        
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import { useAdminStore } from '@/stores/adminStore';


    const treks = ref([]);
    const filteredTreks = ref([]);
    const filterKeys = ref({
        id:null,
        name:""
    });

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

    function filterTreks() {
        const name = filterKeys.value.name.trim().toLowerCase();
        const id = filterKeys.value.id;

        const hasId = id != null && id !== "";
        const hasName = name !== "";

        filteredTreks.value = treks.value.filter((t) => {

            const matchId =
                !hasId || t.trek_id === id;

            const matchName =
                !hasName ||
                t.name.toLowerCase().includes(name);

            return matchId && matchName;
            });
    }
    
    const adminStore = useAdminStore();
    
    async function fetchAllTreks(){
        try{
            const token =adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/treks/all",{
                headers:{Authorization:`Bearer ${token}`}
            });
            treks.value = res.data.data;
            filteredTreks.value = res.data.data
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
     }

    async function commitEdit(status,id){
        if (!confirm(`Are you sure you want to forcefully close Trek #${id}? This cannot be easily undone.`)) return;
        
        try{
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/treks",{trek_id:id,status:status},{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.message);
            fetchAllTreks();
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchAllTreks
    )
</script>

<style scoped>
.green-shadow {
    box-shadow: 0 0.5rem 1rem rgba(25, 135, 84, 0.15) !important;
}

.trek-item {
    transition: background-color 0.2s ease;
}

.trek-item:hover {
    background-color: #fcfcfc; 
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