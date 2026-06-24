<template>
    <div class="row align-items-start fade-in">
        
        <div :class="toEdit ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                
                <div class="card-header bg-white border-bottom p-4 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h4 class="text-success fw-bold mb-0">
                        Pending Approvals
                    </h4>
                    <span class="badge bg-warning text-dark rounded-pill px-3 py-2">
                        {{ treks.length }} Awaiting Review
                    </span>
                </div>

                <div class="card-body p-0">
                    
                    <div v-if="treks.length === 0" class="p-5 text-center text-muted">
                        <div class="fs-2 mb-2">✅</div>
                        <p class="mb-0">All caught up! No trek proposals pending approval.</p>
                    </div>

                    <div class="list-group list-group-flush rounded-bottom-4">
                        
                        <div v-for="trek in treks" :key="trek.trek_id" 
                             class="list-group-item p-4 route-item"
                             :class="{ 'bg-light border-start border-4 border-warning': trek_id === trek.trek_id }">
                            
                            <div class="d-flex justify-content-between align-items-start mb-3">
                                <div>
                                    <h5 class="fw-bold mb-1 text-dark">{{ trek.name }}</h5>
                                    <p class="text-muted small mb-2">📍 {{ trek.location }} (Trek ID: {{ trek.trek_id }})</p>
                                    <div class="d-flex gap-2">
                                        <span class="badge" :class="difficultyBadge(trek.difficulty)">{{ trek.difficulty }}</span>
                                        <span class="badge bg-light text-dark border">{{ trek.total_hours }} hrs</span>
                                    </div>
                                </div>
                                <div class="text-end">
                                    <h4 class="text-success fw-bold mb-0">₹{{ trek.total_cost }}</h4>
                                    <p class="text-muted small mb-0">{{ trek.max_slots }} Slots Proposed</p>
                                </div>
                            </div>

                            <div class="row g-2 mb-3 bg-light p-3 rounded-3 border">
                                <div class="col-sm-6">
                                    <p class="text-muted small fw-bold mb-1">PROPOSED DEPARTURE</p>
                                    <p class="fw-bold small mb-0 text-dark">{{ formatDate(trek.start_date) }}</p>
                                </div>
                                <div class="col-sm-6">
                                    <p class="text-muted small fw-bold mb-1">ESTIMATED RETURN</p>
                                    <p class="fw-bold small mb-0 text-dark">{{ formatDate(trek.end_date) }}</p>
                                </div>
                            </div>
                            
                            <div class="bg-light rounded-3 p-3 mb-3 border">
                                <p class="text-muted small fw-bold mb-2 text-uppercase">Proposed By Staff</p>
                                <div class="d-flex flex-column flex-sm-row justify-content-between gap-2">
                                    <div class="fw-bold text-dark">
                                        {{ trek.creator_name }}
                                    </div>
                                    <div class="d-flex gap-3 small">
                                        <a :href="'mailto:' + trek.creator_email" class="text-decoration-none text-secondary hover-success">✉️ {{ trek.creator_email }}</a>
                                        <a :href="'tel:' + trek.creator_phone" class="text-decoration-none text-secondary hover-success">📞 {{ trek.creator_phone }}</a>
                                    </div>
                                </div>
                            </div>

                            <div class="d-flex flex-wrap justify-content-end align-items-center gap-2 pt-2">
                                
                                <button @click="makeEdit(trek.trek_id, trek.max_slots, trek.total_cost)" 
                                        class="btn btn-sm btn-outline-secondary fw-bold rounded-pill px-4 shadow-sm"
                                        :class="{ 'active': toEdit && trek_id === trek.trek_id }">
                                    Modify Limits
                                </button>
                                
                                <button @click="commitEdit('closed', trek.trek_id)" 
                                        class="btn btn-sm btn-outline-danger fw-bold rounded-pill px-4 shadow-sm">
                                    Reject & Close
                                </button>
                                
                                <button @click="commitEdit('approved', trek.trek_id)" 
                                        class="btn btn-sm btn-success fw-bold rounded-pill px-4 shadow-sm d-flex align-items-center gap-1">
                                    Approve Trek
                                </button>
                            </div>

                        </div>

                    </div>
                </div>
            </div>
        </div>

        <div v-if="toEdit" class="col-lg-5 mb-4 detail-panel">
            
            <div class="card border-0 green-shadow rounded-4 sticky-top" style="top: 20px;">
                
                <div class="card-header bg-white border-bottom p-3 rounded-top-4 d-flex justify-content-between align-items-center">
                    <h5 class="text-success fw-bold mb-0">Modify Proposal</h5>
                    <button type="button" class="btn-close" aria-label="Close panel" @click="closePanel"></button>
                </div>
                
                <div class="card-body p-4">
                    <TrekNeedEdit :trek_id="trek_id" 
                                  :max_slots="max_slots" 
                                  :total_cost="total_cost" 
                                  :key="trek_id"
                                  @edit-complete="handleEditComplete">
                    </TrekNeedEdit>
                </div>

            </div>
        </div>
    </div>
</template>

<script setup>
    import { ref, onMounted } from 'vue';
    import axios from 'axios';
    import TrekNeedEdit from './TrekNeedEdit.vue';
    import { useAdminStore } from '@/stores/adminStore.js';

    const treks = ref([]);

    const trek_id = ref(null);
    const max_slots = ref(null);
    const total_cost = ref(null);
    const toEdit = ref(false);

    function makeEdit(id, slots, cost){
        trek_id.value = id;
        max_slots.value = slots;
        total_cost.value = cost;
        toEdit.value = true;
    }

    function closePanel() {
        toEdit.value = false;
        trek_id.value = null;
    }

    function handleEditComplete() {
        closePanel();
        fetchTreksNeedApproval();
    }

    function difficultyBadge(diff) {
        if(!diff) return 'text-bg-secondary';
        const d = diff.toLowerCase();
        if (d.includes('easy')) return 'text-bg-success';
        if (d.includes('moderate')) return 'text-bg-warning';
        if (d.includes('hard') || d.includes('difficult')) return 'text-bg-danger';
        return 'text-bg-primary';
    }

    const formatDate = (dateStr) => {
        return new Date(dateStr).toLocaleString("en-IN", {
            timeZone: "Asia/Kolkata",
            dateStyle: "medium",
            timeStyle: "short"
        });
    };

    const adminStore = useAdminStore();
     
    async function fetchTreksNeedApproval(){
        try {
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/treks/pending", {
                headers:{ Authorization: `Bearer ${token}` }
            });
            treks.value = res.data.data;
            console.log(res.data.msg);
        }
        catch(e) {
            const errorMessage = e.response?.data?.msg || "";
            adminStore.handleAuthError(errorMessage);
            console.log(`${errorMessage}\n`, e);
        }
     }

     async function commitEdit(status, id){
        if (status === 'closed' && !confirm("Are you sure you want to reject and close this proposal?")) return;

        try {
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/treks", { trek_id: id, status: status }, {
                headers:{ Authorization: `Bearer ${token}` }
            });
            console.log(res.data.msg);
            fetchTreksNeedApproval();
            if (trek_id.value === id) closePanel();
        }
        catch(e) {
            const errorMessage = e.response?.data?.msg || "";
            adminStore.handleAuthError(errorMessage);
            console.log(`${errorMessage}\n`, e);
        }
    }

     onMounted(fetchTreksNeedApproval);
</script>

<style scoped>
.green-shadow {
    box-shadow: 0 0.5rem 1rem rgba(25, 135, 84, 0.15) !important;
    transition: box-shadow 0.3s ease-in-out, transform 0.3s ease-in-out;
}

.transition-col {
    transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

/* does nothing for now */
.detail-panel {
    animation: slideInRight 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

/* does nothing for now */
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

.hover-success:hover {
    color: #198754 !important;
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>