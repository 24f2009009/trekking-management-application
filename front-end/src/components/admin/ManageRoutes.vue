<template>
    <div>
        <h2>manage routes</h2>
        <form @submit.prevent="filterRoutes()">
            <div>
                <label for="id">Filter by Id</label>
                <input type="number" name="id" v-model="filterKeys.id">
            </div>
            <div>
                <label for="name">Filter by Name</label>
                <input type="text" name="name" v-model="filterKeys.name">
            </div>
            <div>
                <label for="difficulty">Filter by Difficulty</label>
                <input type="text" name="difficulty" v-model="filterKeys.difficulty">
            </div>
            <button type="submit">Filter</button>
        </form>
        <table>
            <thead>
                <tr>
                    <th>Route Id</th>
                    <th>Name</th>
                    <th>Location</th>
                    <th>Total Hours</th>
                    <th>Total Kms</th>
                    <th>Description</th>
                    <th>Difficulty</th>
                    <th>Assigned To</th>
                    <th>Update</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="route in filteredRoutes" :key="route.route_id">
                    <td>{{ route.route_id }}</td>
                    <td>{{ route.name }}</td>
                    <td>{{ route.locaiton }}</td>
                    <td>{{ route.total_hours }}</td>
                    <td>{{ route.total_kms }}</td>
                    <td>{{ route.description }}</td>
                    <td>{{ route.difficulty }}</td>
                    <td>{{ route.assigned_to }}</td>
                    <td><button @click="updateRoute(route)">Update</button></td>
                </tr>
            </tbody>
        </table>
        <div v-if="toUpdate">
            <UpdateTrekRoute :route="route" :key="route.route_id"></UpdateTrekRoute>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import UpdateTrekRoute from './UpdateTrekRoute.vue';
    import { useAdminStore } from '@/stores/adminStore.js';

    const toUpdate = ref(false);

    const route = ref({});

    function updateRoute(r){
        toUpdate.value = true;
        route.value = r;
    }

    const routes = ref([]);
    const filteredRoutes = ref([]);
    const filterKeys = ref({
        name:"",
        id:null,
        difficulty:""
    });

    function filterRoutes(){
        const name = filterKeys.value.name.trim().toLowerCase();
        const id = filterKeys.value.id;
        const difficulty = filterKeys.value.difficulty.trim().toLowerCase();

        const hasName = name !== "";
        const hasId = id !== "" && id !== null;
        const hasDifficulty = difficulty !== "";

        filteredRoutes.value = routes.value.filter((r) => {

            const matchName = !hasName
                || r.name.toLowerCase().includes(name);

            const matchId = !hasId 
                || r.route_id === id;
            
            const matchDifficutly = !hasDifficulty
                || r.difficulty.toLowerCase().includes(difficulty);

            
            return matchName && matchId && matchDifficutly;
        })
    }

    const adminStore = useAdminStore();
    
    async function fetchRoutes(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/trek-routes/all",{
                headers:{Authorization:`Bearer ${token}`}
            });
            routes.value = res.data.data;
            filteredRoutes.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchRoutes,
    )
</script>