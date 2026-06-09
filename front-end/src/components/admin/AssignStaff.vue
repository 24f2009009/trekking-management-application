<template>
    <div class="fade-in">
        
        <p class="text-muted small mb-3">
            Assigning to Route ID: <span class="fw-bold text-dark">#{{ props.route_id }}</span>
        </p>

        <div v-if="staffs.length === 0" class="text-center p-4 bg-light rounded-4 border mb-3">
            <div class="fs-3 mb-2">👥</div>
            <p class="text-muted mb-0 small">No active staff members available.</p>
        </div>

        <div class="d-flex flex-column gap-3 max-height-scroll pe-2">
            
            <div v-for="staff in staffs" :key="staff.staff_id" 
                 class="card border border-success-subtle rounded-4 shadow-sm staff-card">
                
                <div class="card-body p-3 d-flex flex-column flex-sm-row justify-content-between align-items-sm-center gap-3">
                    
                    <div>
                        <div class="d-flex align-items-center gap-2 mb-1">
                            <h6 class="fw-bold mb-0 text-dark">{{ staff.name }}</h6>
                            <span class="badge rounded-pill" :class="assignmentBadgeClass(staff.active_assignments)">
                                {{ staff.active_assignments }} Active
                            </span>
                        </div>
                        
                        <div class="d-flex flex-column gap-1 mt-2">
                            <a :href="'mailto:' + staff.email" class="text-muted small text-decoration-none hover-success">
                                ✉️ {{ staff.email }}
                            </a>
                            <a :href="'tel:' + staff.phone" class="text-muted small text-decoration-none hover-success">
                                📞 {{ staff.phone }}
                            </a>
                        </div>
                    </div>
                    
                    <div class="text-end mt-2 mt-sm-0">
                        <button @click="emit('staff-selected', staff.staff_id)" 
                                class="btn btn-sm btn-success rounded-pill px-4 py-2 fw-bold shadow-sm assign-btn">
                            Select Staff
                        </button>
                    </div>

                </div>
            </div>

        </div>

    </div>
</template>

<script setup>
    import { ref,onMounted} from 'vue';
    import axios from 'axios';
    import { useAdminStore } from '@/stores/adminStore';

    const props = defineProps({
        route_id: Number
    })

    let staffs = ref([]);

    const emit = defineEmits(["staff-selected"]);

    const adminStore = useAdminStore();

    function assignmentBadgeClass(count) {
        if (count === 0) return 'bg-success'; 
        if (count > 0 && count <= 2) return 'bg-primary';
        if (count > 2) return 'bg-warning text-dark'; 
        return 'bg-secondary';
    }
    
    async function fetchStaffs(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/staff/active",{
                headers:{Authorization:`Bearer ${token}`}
            });
            staffs.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchStaffs
    )
</script>

<style scoped>
/* Scrollable internal area so the panel itself doesn't grow infinitely */
.max-height-scroll {
    max-height: 60vh;
    overflow-y: auto;
}

/* Custom modern scrollbar */
.max-height-scroll::-webkit-scrollbar {
    width: 6px;
}
.max-height-scroll::-webkit-scrollbar-track {
    background: #f1f1f1; 
    border-radius: 4px;
}
.max-height-scroll::-webkit-scrollbar-thumb {
    background: #c1c1c1; 
    border-radius: 4px;
}
.max-height-scroll::-webkit-scrollbar-thumb:hover {
    background: #a8a8a8; 
}

.staff-card {
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.staff-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 0.25rem 0.75rem rgba(25, 135, 84, 0.15) !important;
}

.hover-success:hover {
    color: #198754 !important;
}

.assign-btn {
    transition: all 0.2s ease;
}

.assign-btn:hover {
    transform: scale(1.05);
}

.fade-in {
    animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>