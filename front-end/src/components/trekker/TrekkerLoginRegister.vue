<template>
    <div>
        <div v-if="toLogin">
            <h2>Trekker Login</h2>
            <form @submit.prevent="trekkerLogin()">
                <div>
                    <label for="email">Email</label>
                    <input type="email" name="email" v-model="loginForm.email" required>
                </div>
                <div>
                    <label for="password">Password</label>
                    <input type="password" name="password" v-model="loginForm.password" required>
                </div>
                <button type="submit">Login</button>
            </form>
            <span>Don't have an account register <a href="#" @click="toLogin=!toLogin">here</a></span>
        </div>
        <div v-else>
            <h2>Trekker Register</h2>
            <form @submit.prevent="trekkerRegister()">
                <div>
                    <label for="name">Name</label>
                    <input type="text" name="name" v-model="registerForm.name" required>
                </div>
                <div>
                    <label for="email">Email</label>
                    <input type="email" name="email" v-model="registerForm.email" required>
                </div>
                <div>
                    <label for="phone">Phone No.</label>
                    <input type="text" name="phone" v-model="registerForm.phone" required>
                </div>
                <div>
                    <label for="password">Password</label>
                    <input type="password" name="password" v-model="registerForm.password" required>
                </div>
                <button type="submit">Register</button>
            </form>
            <span>Already have an account login <a href="#" @click="toLogin=!toLogin">here</a></span>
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
