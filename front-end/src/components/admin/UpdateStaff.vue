<template>
    <div class="fade-in">
        
        <p class="text-muted small mb-4">
            Modifying Staff ID: <span class="fw-bold text-dark">#{{ sendForm.staff_id }}</span>
        </p>

        <form @submit.prevent="updateStaff()">
            
            <div class="mb-3">
                <label for="name" class="form-label fw-bold text-dark small">Full Name</label>
                <input type="text" id="name" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                           v-model="sendForm.name" required>
            </div>

            <div class="mb-3">
                <label for="email" class="form-label fw-bold text-dark small">Email Address</label>
                <input type="email" id="email" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                           v-model="sendForm.email" required>
            </div>

            <div class="row g-2 mb-3">
                <div class="col-sm-6">
                    <label for="phone" class="form-label fw-bold text-dark small">Phone Number</label>
                    <input type="text" id="phone" class="form-control rounded-end-3 bg-light border-0 ps-1" 
                               v-model="sendForm.phone" required>
                </div>

                <div class="col-sm-6">
                    <label for="status" class="form-label fw-bold text-dark small">System Access</label>
                    <select id="status" class="form-select rounded-3 bg-light border-0 custom-select-focus" 
                            v-model="sendForm.status" required>
                        <option value="active">✅ Active</option>
                        <option value="inactive">⏸️ Inactive</option>
                        <option value="blacklisted">🚫 Blacklisted</option>
                    </select>
                </div>
            </div>

            <div class="mb-4">
                <label for="password" class="form-label fw-bold text-dark small">Force Password Reset</label>
                <input type="password" id="password" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                           placeholder="Leave blank to keep current password" v-model="sendForm.password">
                <div class="form-text mt-1 small text-muted">
                    Only fill this field if the staff member requested a password reset.
                </div>
            </div>

            <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2">
                <span>Save Staff Details</span>
            </button>

        </form>
    </div>
</template>


<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useAdminStore } from '@/stores/adminStore';

    const emit = defineEmits(['staff-updated']);

    const props = defineProps({
        form:Object,
    })
    
    let sendForm = ref({
        staff_id:props.form.staff_id,
        name:props.form.name,
        email:props.form.email,
        phone:props.form.phone,
        password:"",
        status:props.form.status
    })

    const adminStore = useAdminStore();

    async function updateStaff(){
        try{
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/staff",
                sendForm.value,{
                    headers:{Authorization:`Bearer ${token}`}
                }
            )
            console.log(res.data.message);
            emit('staff-updated');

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