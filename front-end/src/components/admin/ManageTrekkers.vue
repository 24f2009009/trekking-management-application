<template>
    <div class="fade-in mb-4">
        
        <div class="card border-0 green-shadow rounded-4">
            
            <div class="card-header bg-white border-bottom p-4 rounded-top-4">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h4 class="text-success fw-bold mb-0">
                        <span class="me-2">🎒</span> Trekker Database
                    </h4>
                    <span class="badge bg-success-subtle text-success rounded-pill px-3 py-2">
                        {{ allTrekkers.length }} Registered
                    </span>
                </div>
                
                <form @submit.prevent="filterTrekkers" class="row g-2 bg-light p-3 rounded-3 border align-items-center">
                    <div class="col-sm-6 col-md-4">
                        <input type="number" class="form-control form-control-sm border-0" placeholder="Filter by Trekker ID" v-model.number="filterKeys.id">
                    </div>
                    <div class="col-sm-6 col-md-6">
                        <input type="text" class="form-control form-control-sm border-0" placeholder="Filter by Name" v-model="filterKeys.name">
                    </div>
                    <div class="col-12 col-md-2">
                        <button type="submit" class="btn btn-dark btn-sm w-100 fw-bold">Search</button>
                    </div>
                </form>
            </div>

            <div class="card-body p-0">
                
                <div v-if="filteredTrekkers.length === 0" class="p-5 text-center text-muted">
                    <div class="fs-2 mb-2">🔍</div>
                    <p class="mb-0">No trekkers found matching your filters.</p>
                    <button class="btn btn-link btn-sm text-success mt-2" @click="resetFilters">Clear Filters</button>
                </div>

                <div class="list-group list-group-flush rounded-bottom-4 max-height-scroll">
                    
                    <div v-for="trekker in filteredTrekkers" :key="trekker.trekker_id" class="list-group-item p-4 trekker-item">
                        
                        <div class="row align-items-center">
                            
                            <div class="col-md-7 mb-3 mb-md-0">
                                <div class="d-flex align-items-center gap-2 mb-1">
                                    <h5 class="fw-bold mb-0 text-dark">{{ trekker.name }}</h5>
                                    <span class="badge rounded-pill px-2 py-1" :class="statusBadgeClass(trekker.status)">
                                        {{ trekker.status.toUpperCase() }}
                                    </span>
                                </div>
                                <p class="text-muted small mb-2"><span class="badge bg-light text-secondary border me-1">Trekker ID: {{ trekker.trekker_id }}</span></p>
                                
                                <div class="d-flex flex-wrap gap-3">
                                    <a :href="'mailto:' + trekker.email" class="text-muted small text-decoration-none hover-success">✉️ {{ trekker.email }}</a>
                                    <a :href="'tel:' + trekker.phone" class="text-muted small text-decoration-none hover-success">📞 {{ trekker.phone }}</a>
                                </div>
                            </div>
                            
                            <div class="col-md-5">
                                <label class="form-label text-muted small fw-bold mb-1" style="font-size: 0.7rem;">MODIFY ACCESS</label>
                                
                                <form @submit.prevent="changeStatus(trekker.trekker_id, trekker.status)">
                                    <div class="input-group input-group-sm shadow-none">
                                        
                                        <select class="form-select bg-light border-0" v-model="trekker.status" required>
                                            <option value="active">✅ Active (Allow Bookings)</option>
                                            <option value="inactive">⏸️ Inactive (Suspend Access)</option>
                                            <option value="blacklisted">🚫 Blacklist (Ban User)</option>
                                        </select>
                                        
                                        <button type="submit" class="btn fw-bold px-3"
                                                :class="actionButtonClass(trekker.status)">
                                            Save
                                        </button>
                                        
                                    </div>
                                </form>
                                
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
    import { useRouter } from 'vue-router';
    import { useAdminStore } from '@/stores/adminStore';

    const router = useRouter();
    const allTrekkers = ref([]);
    const filteredTrekkers = ref([]);
    const filterKeys = ref({
        id:null,
        name:""
    });

    const status = ref("");

    function filterTrekkers(){
        const name = filterKeys.value.name.trim().toLowerCase();
        const id = filterKeys.value.id;

        const hasId = id != null && id !== "";
        const hasName = name !== "";

        filteredTrekkers.value = allTrekkers.value.filter((t) => {

            const matchId =
                !hasId || t.trekker_id === id;

            const matchName =
                !hasName ||
                t.name.toLowerCase().includes(name);

            return matchId && matchName;
            });
    }

    function resetFilters() {
        filterKeys.value = { id: null, name: "" };
        filteredTrekkers.value = allTrekkers.value;
    }

    function statusBadgeClass(status) {
        if (!status) return 'bg-secondary';
        const s = status.toLowerCase();
        if (s === 'active') return 'text-bg-success';
        if (s === 'inactive') return 'text-bg-warning';
        if (s === 'blacklisted') return 'text-bg-danger';
        return 'text-bg-secondary';
    }

    function actionButtonClass(selectedStatus) {
        if (!selectedStatus) return 'btn-dark';
        const s = selectedStatus.toLowerCase();
        if (s === 'active') return 'btn-success';
        if (s === 'inactive') return 'btn-warning text-dark';
        if (s === 'blacklisted') return 'btn-danger';
        return 'btn-dark';
    }

    const adminStore = useAdminStore();

    async function changeStatus(id,s){
        if (s === 'blacklisted' && !confirm(`Are you absolutely sure you want to BLACKLIST Trekker #${id}? They will be banned from the platform.`)) return;

        status.value = s;
        try{
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/trekkers",
                {trekker_id:id,status:status.value},{
                    headers:{Authorization:`Bearer ${token}`}
                }
            );
            console.log(res.data.message);
            fetchTrekkers();
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    
    async function fetchTrekkers(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/trekkers",{
                headers:{Authorization:`Bearer ${token}`}
            });
            allTrekkers.value = res.data.data;
            filteredTrekkers.value = res.data.data;
            console.log(res.data.message);
        }   
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchTrekkers
    )
</script>

<style scoped>
.green-shadow {
    box-shadow: 0 0.5rem 1rem rgba(25, 135, 84, 0.15) !important;
}

.trekker-item {
    transition: background-color 0.2s ease;
}

.trekker-item:hover {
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

.custom-select-focus:focus {
    background-color: #fff !important;
    border: 2px solid #198754 !important;
    box-shadow: 0 0 0 0.25rem rgba(25, 135, 84, 0.25);
    z-index: 10;
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>