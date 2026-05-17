<template>
    <div>
        <h2>Staff Login</h2>
        <form @submit.prevent="staffLogin()">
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

    const emit = defineEmits(["logged-in"])

    let form = ref({
        email:"",
        password:""
    })

    async function staffLogin(){
        try{
            const res = await axios.post("http://localhost:5001/api/staff/login",form.value)
            const data = res.data;
            console.log(data.message);
            localStorage.setItem("staff_token",data.token);
            form.value.email = "";
            form.value.password = "";
            emit("logged-in");
        }
        catch(error){
            console.log("Error Occured\n",error)
        }
    }
</script>