<template>
    <div class="row justify-content-center fade-in">
        <div class="col-12 col-md-10 col-lg-8 py-3">
            
            <div class="text-center mb-5">
                <h3 class="text-success fw-bold">
                    Register New Staff
                </h3>
                <p class="text-muted small">Create a new staff account to help manage trek routes and bookings.</p>
            </div>

            <form @submit.prevent="addStaff()">
                
                <div class="mb-4">
                    <label for="name" class="form-label fw-bold text-dark small">Full Name</label>
                    <input type="text" id="name" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                               placeholder="e.g. Amit Jain" v-model="form.name" required>
                </div>

                <div class="mb-4">
                    <label for="email" class="form-label fw-bold text-dark small">Email Address</label>
                    <input type="email" id="email" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                               placeholder="staff@trekker.com" v-model="form.email" required>
                </div>

                <div class="mb-4">
                    <label for="phone" class="form-label fw-bold text-dark small">Phone Number</label>
                    <input type="text" id="phone" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                               placeholder="+91 999-999-9990" v-model="form.phone" required>
                </div>

                <div class="mb-5">
                    <label for="password" class="form-label fw-bold text-dark small">Password</label>
                    <input type="password" id="password" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                               placeholder="set password" v-model="form.password" required>
                </div>

                <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2">
                    <span>Create Staff Account</span>
                </button>

            </form>
        </div>
    </div>
</template>


<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import { useAdminStore } from '@/stores/adminStore';

    const router = useRouter();

    let form = ref({
        name:"",
        email:"",
        phone:"",
        password:""
    })

    const adminStore = useAdminStore();

    async function addStaff(){
        try{
            const token = adminStore.token;
            const res = await axios.post("http://localhost:5001/api/admin/staff",
                form.value,{
                    headers:{Authorization:`Bearer ${token}`}
                }
            )
            console.log(res.data.message);
            router.replace("/admin");

        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }
</script>

<style scoped>
.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>