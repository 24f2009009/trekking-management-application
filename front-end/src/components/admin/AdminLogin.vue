<template>
    <div>
        <h2>Admin Login</h2>
        <form @submit.prevent="adminLogin()">
            <div>
                <label for="email">Email</label>
                <input type="email" name="email" v-model="form.email" required>
            </div>
            <div>
                <label for="password">Password</label>
                <input type="password" name="password" v-model="form.password" required>
            </div>
            <button type="submit">Login</button>
        </form>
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

            form.value.email = "";
            form.value.password = "";
        }
        catch(error){
            console.log("Error Occured\n",error)
        }
    }
</script>