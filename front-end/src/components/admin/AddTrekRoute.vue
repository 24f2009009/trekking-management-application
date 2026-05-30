<template>
    <div>
        <h2>Add Trek Route</h2>
        <form @submit.prevent="addTrekRoute()">
            <div>
                <label for="name">Name</label>
                <input type="text" name="name" v-model="form.name" required>
            </div>
            <div>
                <label for="location">Location</label>
                <input type="text" name="location" v-model="form.location" required>
            </div>
            <div>
                <label for="total_hours">Total Hours</label>
                <input type="number" name="total_hours" v-model.number="form.total_hours" required>
            </div>
            <div>
                <label for="total_kms">Total Kms</label>
                <input type="number" step="0.1" v-model.number="form.total_kms" required>
            </div>
            <div>
                <label for="description">Description</label>
                <textarea name="description" v-model="form.description"></textarea>
            </div>
            <div>
                <label for="difficulty">Difficulty</label>
                <select name="difficulty" v-model="form.difficulty" required>
                    <option value="easy">Easy</option>
                    <option value="moderate">Moderate</option>
                    <option value="hard">Hard</option>
                </select>
            </div>
            <button type="submit">+Add Trek Route</button>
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
        location:"",
        total_hours:null,
        total_kms:null,
        description:"",
        difficulty:""
    })

    const adminStore = useAdminStore();

    async function addTrekRoute(){
        try{
            const token = adminStore.token;
            const res = await axios.post("http://localhost:5001/api/admin/trek-routes",
                form.value,
                {headers:{
                    Authorization:`Bearer ${token}`
                }}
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