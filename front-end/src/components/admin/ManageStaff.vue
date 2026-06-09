<template>
    <div class="row align-items-start fade-in mb-4">
        
        <div :class="toUpdate ? 'col-lg-7' : 'col-12'" class="transition-col mb-4">
            
            <div class="card border-0 green-shadow rounded-4">
                
                <div class="card-header bg-white border-bottom p-4 rounded-top-4">
                    <div class="d-flex justify-content-between align-items-center mb-3">
                        <h4 class="text-success fw-bold mb-0">
                            Staff Directory
                        </h4>
                        <span class="badge bg-success-subtle text-success rounded-pill px-3 py-2">
                            {{ staffs.length }} Total Members
                        </span>
                    </div>
                    
                    <form @submit.prevent="filterStaff" class="row g-2 bg-light p-3 rounded-3 border">
                        <div class="col-sm-6 col-md-4">
                            <input type="number" class="form-control form-control-sm border-0" placeholder="Staff ID" v-model.number="filterKeys.id">
                        </div>
                        <div class="col-sm-6 col-md-6">
                            <input type="text" class="form-control form-control-sm border-0" placeholder="Staff Name" v-model="filterKeys.name">
                        </div>
                        <div class="col-12 col-md-2">
                            <button type="submit" class="btn btn-dark btn-sm w-100 fw-bold">Filter</button>
                        </div>
                    </form>
                </div>

                <div class="card-body p-0">
                    
                    <div v-if="filteredStaffs.length === 0" class="p-5 text-center text-muted">
                        <div class="fs-2 mb-2">🔍</div>
                        <p class="mb-0">No staff members found matching your filters.</p>
                        <button class="btn btn-link btn-sm text-success mt-2" @click="resetFilters">Clear Filters</button>
                    </div>

                    <div class="list-group list-group-flush rounded-bottom-4 max-height-scroll">
                        
                        <div v-for="staff in filteredStaffs" :key="staff.staff_id" 
                             class="list-group-item p-4 route-item"
                             :class="{ 'bg-light border-start border-4 border-success': toUpdate && form.staff_id === staff.staff_id }">
                            
                            <div class="d-flex justify-content-between align-items-start flex-column flex-sm-row gap-3">
                                
                                <div class="w-100">
                                    <div class="d-flex justify-content-between align-items-center mb-2">
                                        <div class="d-flex align-items-center gap-2">
                                            <h5 class="fw-bold mb-0 text-dark">{{ staff.name }}</h5>
                                            <span class="badge rounded-pill px-2 py-1" :class="statusBadgeClass(staff.status)">
                                                {{ staff.status.toUpperCase() }}
                                            </span>
                                        </div>
                                        <span class="badge bg-light text-secondary border small">Staff ID: {{ staff.staff_id }}</span>
                                    </div>
                                    
                                    <div class="d-flex flex-wrap gap-3 mb-2">
                                        <a :href="'mailto:' + staff.email" class="text-muted small text-decoration-none hover-success">✉️ {{ staff.email }}</a>
                                        <a :href="'tel:' + staff.phone" class="text-muted small text-decoration-none hover-success">📞 {{ staff.phone }}</a>
                                    </div>
                                    
                                    <div class="mt-2">
                                        <span class="badge" :class="assignmentBadgeClass(staff.active_assignments)">
                                            {{ staff.active_assignments }} Active Assignments
                                        </span>
                                    </div>
                                </div>
                                
                                <div class="ms-sm-3 mt-2 mt-sm-0 align-self-sm-center text-end">
                                    <button @click="updateStaff(staff)" 
                                            class="btn btn-sm rounded-pill fw-bold px-4 text-nowrap shadow-sm"
                                            :class="toUpdate && form.staff_id === staff.staff_id ? 'btn-success' : 'btn-outline-secondary'">
                                        {{ toUpdate && form.staff_id === staff.staff_id ? 'Updating...' : 'Update Details' }}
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
                    <h5 class="text-success fw-bold mb-0">Modify Staff Profile</h5>
                    <button type="button" class="btn-close" aria-label="Close panel" @click="closePanel"></button>
                </div>
                
                <div class="card-body p-4">
                    <UpdateStaff :form="form" :key="form.staff_id" @staff-updated="handleStaffUpdated"></UpdateStaff>
                </div>

            </div>
        </div>
    </div>
</template>


<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import UpdateStaff from './UpdateStaff.vue';
    import { useAdminStore } from '@/stores/adminStore.js';

    let staffs = ref([]);
    let filteredStaffs = ref([]);

    const filterKeys = ref({
        name:"",
        id:null
    });

    const toUpdate = ref(false);

    const form = ref({
        staff_id:null,
        email:"",
        name:"",
        phone:"",
        status:""
    });

    function closePanel() {
        toUpdate.value = false;
    }

    function handleStaffUpdated() {
        closePanel();
        fetchStaff();
    }

    function filterStaff(){
        const name = filterKeys.value.name.trim().toLowerCase();
        const id = filterKeys.value.id;

        const hasName = name !== "";
        const hasId = id !== null && id !== "";

        filteredStaffs.value = staffs.value.filter((s) => {
            const matchName = !hasName || s.name.toLowerCase().includes(name);
            const matchId = !hasId || s.staff_id === id;
            return matchName && matchId;
        });
    }

    function resetFilters() {
        filterKeys.value = { name: "", id: null };
        filteredStaffs.value = staffs.value;
    }

    function statusBadgeClass(status) {
        if (!status) return 'bg-secondary';
        const s = status.toLowerCase();
        if (s === 'active') return 'text-bg-success';
        if (s === 'inactive') return 'text-bg-danger';
        return 'text-bg-secondary';
    }

    function assignmentBadgeClass(count) {
        if (count === 0) return 'bg-success'; 
        if (count > 0 && count <= 2) return 'bg-primary'; 
        if (count > 2) return 'bg-warning text-dark'; 
        return 'bg-secondary';
    }
    
    function updateStaff(staff){
        toUpdate.value = true;
        form.value.staff_id = staff.staff_id;
        form.value.email = staff.email;
        form.value.name = staff.name;
        form.value.phone = staff.phone;
        form.value.status = staff.status;
    }

    const adminStore = useAdminStore();

    async function fetchStaff(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/staff/all",{
                headers:{Authorization:`Bearer ${token}`}
            });
            staffs.value = res.data.data;
            filteredStaffs.value = res.data.data;
            console.log("staffs fetched with success");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchStaff,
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

.hover-success:hover {
    color: #198754 !important;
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