<template>
    <div class="fade-in">
        
        <p class="text-muted small mb-4">
            Modifying Route ID: <span class="fw-bold text-dark">#{{ props.route.route_id }}</span>
        </p>

        <form @submit.prevent="updateTrekRoute()">
            
            <div class="mb-3">
                <label for="name" class="form-label fw-bold text-dark small">Route Name</label>
                <input type="text" id="name" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                           v-model="sendform.name" required>
            </div>

            <div class="mb-3">
                <label for="location" class="form-label fw-bold text-dark small">Location</label>
                <input type="text" id="location" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                           v-model="sendform.location" required>
            </div>

            <div class="row g-2 mb-3">
                <div class="col-6">
                    <label for="total_hours" class="form-label fw-bold text-dark small">Hours</label>
                    <input type="number" id="total_hours" class="form-control rounded-end-3 bg-light border-0 ps-1" 
                               v-model.number="sendform.total_hours" min="1" required>
                </div>

                <div class="col-6">
                    <label for="total_kms" class="form-label fw-bold text-dark small">KMs</label>
                    <input type="number" id="total_kms" class="form-control rounded-end-3 bg-light border-0 ps-1" 
                               step="0.1" v-model.number="sendform.total_kms" min="0.1" required>
                </div>
            </div>

            <div class="row g-2 mb-3">
                <div class="col-6">
                    <label for="difficulty" class="form-label fw-bold text-dark small">Difficulty</label>
                    <select id="difficulty" class="form-select rounded-3 bg-light border-0 custom-select-focus" 
                            v-model="sendform.difficulty" required>
                        <option value="easy">🟢 Easy</option>
                        <option value="moderate">🟡 Moderate</option>
                        <option value="hard">🔴 Hard</option>
                    </select>
                </div>

                <div class="col-6">
                    <label for="status" class="form-label fw-bold text-dark small">System Status</label>
                    <select id="status" class="form-select rounded-3 bg-light border-0 custom-select-focus" 
                            v-model="sendform.status" required>
                        <option value="active">✅ Active</option>
                        <option value="inactive">⏸️ Inactive</option>
                    </select>
                </div>
            </div>

            <div class="mb-4">
                <label for="description" class="form-label fw-bold text-dark small">Route Description</label>
                <textarea id="description" class="form-control rounded-3 bg-light border-0 p-3 custom-select-focus" 
                          rows="4" v-model="sendform.description" required></textarea>
            </div>

            <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2">
                <span>Save Route Updates</span>
            </button>

        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useAdminStore } from '@/stores/adminStore';

    const emit = defineEmits(['route-updated']);

    const props = defineProps({
        route:Object,
    })

    let sendform = ref({
        route_id:props.route.route_id,
        name:props.route.name,
        location:props.route.location,
        total_hours:props.route.total_hours,
        total_kms:props.route.total_kms,
        description:props.route.description,
        difficulty:props.route.difficulty,
        status:props.route.status
    })

    const adminStore = useAdminStore();

    async function updateTrekRoute(){
        try{
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/trek-routes",
                sendform.value,
                {headers:{
                    Authorization:`Bearer ${token}`
                }}
            )
            console.log(res.data.message);
            emit("route-updated");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}`,e);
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