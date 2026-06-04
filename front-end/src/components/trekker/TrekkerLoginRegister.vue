<template>
    <div class="row justify-content-center align-items-center mt-4">
        
        <div class="col-12 col-md-8 col-lg-5">
            
            <div class="card border-0 green-shadow rounded-4">
                <div class="card-body p-4 p-md-5">
                    
                    <!-- ================= LOGIN SECTION ================= -->
                    <div v-if="toLogin">
                        <h2 class="text-center mb-4 fw-bold text-success">Trekker Login</h2>
                        
                        <form @submit.prevent="trekkerLogin()">
                            <div class="mb-3">
                                <label for="email" class="form-label fw-medium text-muted">Email Address</label>
                                <input type="email" id="email" class="form-control" v-model="loginForm.email" required placeholder="name@example.com">
                            </div>
                            
                            <div class="mb-4">
                                <label for="password" class="form-label fw-medium text-muted">Password</label>
                                <input type="password" id="password" class="form-control" v-model="loginForm.password" required placeholder="Enter password">
                            </div>
                            
                            <button type="submit" class="btn btn-success w-100 py-2 fw-bold rounded-pill">Login</button>
                        </form>
                        
                        <div class="text-center mt-4 text-muted">
                            Don't have an account? 
                            <a href="#" @click.prevent="toLogin = false" class="text-success text-decoration-none fw-bold">Register here</a>
                        </div>
                    </div>

                    <!-- ================= REGISTER SECTION ================= -->
                    <div v-else>
                        <h2 class="text-center mb-4 fw-bold text-success">Join the Trail</h2>
                        
                        <form @submit.prevent="trekkerRegister()">
                            <div class="mb-3">
                                <label for="name" class="form-label fw-medium text-muted">Full Name</label>
                                <input type="text" id="name" class="form-control" v-model="registerForm.name" required placeholder="John Doe">
                            </div>
                            
                            <div class="mb-3">
                                <label for="email" class="form-label fw-medium text-muted">Email Address</label>
                                <input type="email" id="email" class="form-control" v-model="registerForm.email" required placeholder="name@example.com">
                            </div>
                            
                            <div class="mb-3">
                                <label for="phone" class="form-label fw-medium text-muted">Phone No.</label>
                                <input type="text" id="phone" class="form-control" v-model="registerForm.phone" required placeholder="+1 234 567 890">
                            </div>
                            
                            <div class="mb-4">
                                <label for="password" class="form-label fw-medium text-muted">Password</label>
                                <input type="password" id="password" class="form-control" v-model="registerForm.password" required placeholder="Create a password">
                            </div>
                            
                            <button type="submit" class="btn btn-success w-100 py-2 fw-bold rounded-pill">Register</button>
                        </form>
                        
                        <div class="text-center mt-4 text-muted">
                            Already have an account? 
                            <a href="#" @click.prevent="toLogin = true" class="text-success text-decoration-none fw-bold">Login here</a>
                        </div>
                    </div>

                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useTrekkerStore } from '@/stores/trekkerStore';
    
    
    let toLogin = ref(true);
    let loginForm = ref({
        email:"",
        password:""
    })

    let registerForm = ref({
        name:"",
        email:"",
        phone:"",
        password:""
    })

    const trekkerStore = useTrekkerStore();

    async function trekkerLogin(){
        try{
            const res = await axios.post("http://localhost:5001/api/trekker/login",loginForm.value)
            const data = res.data;
            console.log(data.msg);

            trekkerStore.login(data.token);
            
            loginForm.value.email = "";
            loginForm.value.password = "";
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    async function trekkerRegister(){
        try{
            const res = await axios.post("http://localhost:5001/api/trekker",registerForm.value)
            const data = res.data;
            console.log(data.msg);
            registerForm.value.email = "";
            registerForm.value.password = "";
            registerForm.value.name = "";
            registerForm.value.phone = "";
            alert("Register successfull, please login");
            toLogin.value = true;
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
        transition: box-shadow 0.3s ease-in-out;
    }

    .green-shadow:hover {
        box-shadow: 0 1rem 2rem rgba(25, 135, 84, 0.2) !important;
}
</style>