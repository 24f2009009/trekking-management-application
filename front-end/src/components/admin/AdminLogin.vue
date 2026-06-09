<template>
    <div class="card border-0 green-shadow rounded-4 fade-in">
        
        <div class="card-header bg-white border-bottom p-4 rounded-top-4 text-center">
            <h3 class="text-success fw-bold mb-0">System Admin</h3>
            <p class="text-muted small mb-0 mt-1">Authenticate to access the command center</p>
        </div>
        
        <div class="card-body p-4 p-md-5">
            <form @submit.prevent="adminLogin()">
                
                <div class="mb-4">
                    <label for="email" class="form-label fw-bold text-dark small">Administrator Email</label>
                    <input type="email" id="email" class="form-control form-control-lg rounded-3 bg-light border-0" 
                           placeholder="admin@trekker.com" v-model="form.email" required>
                </div>
                
                <div class="mb-5">
                    <label for="password" class="form-label fw-bold text-dark small">Secure Password</label>
                    <input type="password" id="password" class="form-control form-control-lg rounded-3 bg-light border-0" 
                           placeholder="Enter your password" v-model="form.password" required>
                </div>
                
                <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2">
                    <span>Authenticate</span>
                </button>
                
            </form>
        </div>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useAdminStore } from '@/stores/adminStore';


    let form = ref({
        email:"",
        password:""
    })

    const adminStore = useAdminStore();

    async function adminLogin(){
        try{
            const res = await axios.post("http://localhost:5001/api/admin/login",form.value)
            const data = res.data;
            console.log(data.message);
            
            adminStore.login(data.token);
        }
        catch(error){
            form.value.email = "";
            form.value.password = "";
            console.log("Error Occured\n",error)
        }
    }
</script>

<style scoped>
.green-shadow {
    box-shadow: 0 0.5rem 1rem rgba(25, 135, 84, 0.15) !important;
}

.form-control:focus {
    background-color: #fff !important;
    border: 2px solid #198754 !important;
    box-shadow: 0 0 0 0.25rem rgba(25, 135, 84, 0.25);
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>