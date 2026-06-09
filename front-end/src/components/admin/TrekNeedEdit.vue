<template>
    <div class="fade-in">
        
        <p class="text-muted small mb-4">
            Modifying Proposal ID: <span class="fw-bold text-dark">#{{ props.trek_id }}</span>
        </p>

        <form @submit.prevent="commitEdit()">
            
            <div class="mb-4">
                <label for="max_slots" class="form-label fw-bold text-dark small">Maximum Capacity</label>
                 <input type="number" id="max_slots" 
                           class="form-control rounded-end-3 bg-light border-0 ps-2" 
                           v-model.number="form.max_slots" min="1" required>
                <div class="form-text mt-1 small text-muted">Original proposal: {{ props.max_slots }} slots</div>
            </div>

            <div class="mb-4">
                <label for="total_cost" class="form-label fw-bold text-dark small">Total Cost (Per Trekker)</label>
                <input type="number" id="total_cost" 
                           class="form-control rounded-end-3 bg-light border-0 ps-1" 
                           v-model.number="form.total_cost" min="0" required>
                <div class="form-text mt-1 small text-muted">Original proposal:₹{{ props.total_cost }}</div>
            </div>

            <div class="mb-5">
                <label for="status" class="form-label fw-bold text-dark small">Decision</label>
                <select id="status" class="form-select form-select-lg rounded-3 bg-light border-0 custom-select-focus" 
                        v-model="form.status" required>
                    <option value="" disabled>Select final action...</option>
                    <option value="approved">✅ Approve with these edits</option>
                    <option value="closed">❌ Reject and Close proposal</option>
                </select>
            </div>

            <button type="submit" class="btn w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2"
                    :class="form.status === 'closed' ? 'btn-danger' : 'btn-success'">
                
                <span v-if="form.status === 'closed'">
                    Confirm Rejection
                </span>
                
                <span v-else>
                    Save & Approve
                </span>
            </button>

        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useAdminStore } from '@/stores/adminStore';

    const emit = defineEmits(['edit-complete']);

    const props = defineProps({
        trek_id:Number,
        max_slots:Number,
        total_cost:Number
    })

    const form = ref({
        trek_id:props.trek_id,
        max_slots:props.max_slots,
        total_cost:props.total_cost,
        status:""
    })

    const adminStore = useAdminStore();

    async function commitEdit(){
        try{
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/treks",form.value,{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.message);
            emit("edit-complete");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);
            
            console.log(`${errorMessage}\n`,e);
        }
    }
</script>

<style scoped>
.input-group:focus-within .input-group-text,
.input-group:focus-within .form-control {
    background-color: #fff !important;
    border-top: 2px solid #198754 !important;
    border-bottom: 2px solid #198754 !important;
}

.input-group:focus-within .input-group-text {
    border-left: 2px solid #198754 !important;
}

.input-group:focus-within .form-control {
    border-right: 2px solid #198754 !important;
    box-shadow: none;
}

.custom-select-focus:focus {
    background-color: #fff !important;
    border: 2px solid #198754 !important;
    box-shadow: 0 0 0 0.25rem rgba(25, 135, 84, 0.25);
}

.fade-in {
    animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>