<template>
    <div>
        <h2>Update Details</h2>
        <form @submit.prevent="updateDetails()">
            <div>
                <label for="email">Email</label>
                <input type="email" name="email" v-model="form.email" >
            </div>
            <div>
                <label for="name">Name</label>
                <input type="text" name="name" v-model="form.name" >
            </div>
            <div>
                <label for="phone">Phone No.</label>
                <input type="text" name="phone" v-model="form.phone" >
            </div>
            <div>
                <label for="password">Password</label>
                <input type="password" name="password" v-model="form.password">
            </div>
            <button type="submit">+- Update Details</button>
        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import { useTrekkerStore } from '@/stores/trekkerStore';

    const router = useRouter();
    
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
            console.log(res.data.msg);
            router.replace("/trekker");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }
</script>