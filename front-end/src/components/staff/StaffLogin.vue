<template>
    <div class="card border-0 green-shadow rounded-4">
        
        <div class="card-header bg-white border-bottom p-4 rounded-top-4 text-center">
            <h3 class="text-success fw-bold mb-0">Staff Portal</h3>
            <p class="text-muted small mb-0 mt-1">Sign in to manage routes and bookings</p>
        </div>
        
        <div class="card-body p-4 p-md-5">
            <form @submit.prevent="staffLogin()">
                
                <div class="mb-4">
                    <label for="email" class="form-label fw-bold text-dark small">Email Address</label>
                    <input type="email" id="email" class="form-control form-control-lg rounded-3 bg-light border-0" 
                           placeholder="staff@trekker.com" v-model="form.email" required>
                </div>
                
                <div class="mb-5">
                    <label for="password" class="form-label fw-bold text-dark small">Password</label>
                    <input type="password" id="password" class="form-control form-control-lg rounded-3 bg-light border-0" 
                           placeholder="Enter your password" v-model="form.password" required>
                </div>
                
                <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2">
                    <span>Login to Dashboard</span>
                </button>
                
            </form>
        </div>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useStaffStore } from '@/stores/staffStore';


    let form = ref({
        email:"",
        password:""
    })

    const staffStore = useStaffStore();
    
    async function staffLogin(){
        try{
            const res = await axios.post("http://localhost:5001/api/staff/login",form.value)
            const data = res.data;
            console.log(data.msg);
            
            staffStore.login(data.token);

            form.value.email = "";
            form.value.password = "";
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            console.log(`${errorMessage}\n`,e);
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
</style>