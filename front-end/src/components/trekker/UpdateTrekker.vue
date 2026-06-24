<template>
    <div class="row justify-content-center fade-in">
        <div class="col-12 col-md-8 col-lg-6">
            
            <div class="card border-0 green-shadow rounded-4 mt-2">
                <div class="card-header bg-white border-bottom p-4 rounded-top-4">
                    <h4 class="text-success fw-bold mb-0">
                        Update Profile Details
                    </h4>
                </div>
                
                <div class="card-body p-4 p-md-5">
                    <form @submit.prevent="updateDetails()">
                        
                        <div class="mb-4">
                            <label for="email" class="form-label fw-bold text-dark small">Email Address</label>
                            <input type="email" id="email" class="form-control form-control-lg rounded-3 bg-light border-0" 
                                   placeholder="e.g. trekker@example.com" v-model="form.email">
                            <div class="form-text mt-2 small text-muted">
                                Only fill this out if you wish to change your email.
                            </div>
                        </div>
                        
                        <div class="mb-4">
                            <label for="name" class="form-label fw-bold text-dark small">Full Name</label>
                            <input type="text" id="name" class="form-control form-control-lg rounded-3 bg-light border-0" 
                                   placeholder="e.g. Amit Jain" v-model="form.name">
                            <div class="form-text mt-2 small text-muted">
                                Only fill this out if you wish to change your name.
                            </div>
                        </div>
                        
                        <div class="mb-4">
                            <label for="phone" class="form-label fw-bold text-dark small">Phone Number</label>
                            <input type="text" id="phone" class="form-control form-control-lg rounded-3 bg-light border-0" 
                                   placeholder="e.g. +91 999-999-9990" v-model="form.phone">
                            <div class="form-text mt-2 small text-muted">
                                Only fill this out if you wish to change your phone number.
                            </div>
                        </div>
                        
                        <div class="mb-5">
                            <label for="password" class="form-label fw-bold text-dark small">New Password</label>
                            <input type="password" id="password" class="form-control form-control-lg rounded-3 bg-light border-0" 
                                   placeholder="Leave blank to keep current password" v-model="form.password">
                            <div class="form-text mt-2 small text-muted">
                                Only fill this out if you wish to change your password.
                            </div>
                        </div>
                        
                        <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2">
                            <span>Update Details</span>
                        </button>
                    </form>
                </div>
            </div>

        </div>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useTrekkerStore } from '@/stores/trekkerStore';
    
    let form = ref({
        email:"",
        name:"",
        phone:"",
        password:""
    })

    const trekkerStore = useTrekkerStore();

    async function updateDetails(){
        try{
            const token = trekkerStore.token;
            const res = await axios.patch("http://localhost:5001/api/trekker",form.value,{
                headers:{Authorization:`Bearer ${token}`}
            });
            alert(res.data.msg);
            form.value.email = "";
            form.value.name = "";
            form.value.phone = "";
            form.value.password = "";
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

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

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>