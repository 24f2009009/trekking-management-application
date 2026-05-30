<template>
    <div>
        <h2>Update Trek Route(for route id = {{ props.route.route_id }})</h2>
        <form @submit.prevent="updateTrekRoute()">
            <div>
                <label for="name">Name</label>
                <input type="text" name="name" v-model="sendform.name" >
            </div>
            <div>
                <label for="location">Location</label>
                <input type="text" name="location" v-model="sendform.location" >
            </div>
            <div>
                <label for="total_hours">Total Hours</label>
                <input type="number" name="total_hours" v-model.number="sendform.total_hours" >
            </div>
            <div>
                <label for="total_kms">Total Kms</label>
                <input type="number" step="0.1" v-model.number="sendform.total_kms" >
            </div>
            <div>
                <label for="description">Description</label>
                <textarea name="description" v-model="sendform.description"></textarea>
            </div>
            <div>
                <label for="difficulty">Difficulty</label>
                <select name="difficulty" v-model="sendform.difficulty" >
                    <option value="easy">Easy</option>
                    <option value="moderate">Moderate</option>
                    <option value="hard">Hard</option>
                </select>
            </div>
            <div>
                <label for="status">Status</label>
                <select name="status" v-model="sendform.status" >
                    <option value="active">Active</option>
                    <option value="inactive">Inactive</option>
                </select>
            </div>
            <button type="submit">+Update Trek Route</button>
        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import { useAdminStore } from '@/stores/adminStore';

    const router = useRouter();

    const props = defineProps({
        route:Object,
    })

    let sendform = ref({
        route_id:props.route.route_id,
        name:props.route.name,
        location:props.route.location,
        total_hours:props.route.total_hours,
        total_kms:props.route.total_kms,
        description:props.route.description,
        difficulty:props.route.difficulty,
        status:props.route.status
    })

    const adminStore = useAdminStore();

    async function updateTrekRoute(){
        try{
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/trek-routes",
                sendform.value,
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

            console.log(`${errorMessage}`,e);
        }
    }
</script>