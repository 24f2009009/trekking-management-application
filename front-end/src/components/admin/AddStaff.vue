<template>
    <div>
        <h2>add staff</h2>
        <form @submit.prevent="addStaff()">
            <div>
                <label for="name">Name</label>
                <input type="text" name="name" v-model="form.name" required>
            </div>
            <div>
                <label for="email">Email</label>
                <input type="email" name="email" v-model="form.email" required>
            </div>
            <div>
                <label for="phone">Phone No.</label>
                <input type="text" name="phone" v-model="form.phone" required>
            </div>
            <div>
                <label for="password">Password</label>
                <input type="password" name="password" v-model="form.password" required>
            </div>
            <button type="submit">+Add Staff</button>
        </form>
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