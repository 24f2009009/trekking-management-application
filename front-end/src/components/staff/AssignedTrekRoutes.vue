<template>
    <div>
        <h2>see assigned trek routes</h2>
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
                    <th>Plan Trek</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="route in routes" :key="route.route_id">
                    <td>{{ route.route_id }}</td>
                    <td>{{ route.name }}</td>
                    <td>{{ route.location }}</td>
                    <td>{{ route.total_hours }}</td>
                    <td>{{ route.total_kms }}</td>
                    <td>{{ route.description }}</td>
                    <td>{{ route.difficulty }}</td>
                    <td>{{ route.assigned_to }}</td>
                    <td><button @click="planTrek(route.route_id)">Plan Trek</button></td>
                </tr>
            </tbody>
        </table>
        <div v-if="toPlanTrek">
            <PlanTrek :route_id="route_id" :key="route_id"></PlanTrek>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import PlanTrek from './PlanTrek.vue';
    import { useStaffStore } from '@/stores/staffStore.js';

    let routes = ref([]);
    let toPlanTrek = ref(false);
    let route_id = ref(null);

    function planTrek(id){
        route_id.value = id,
        toPlanTrek.value = true;
    }

    const staffStore = useStaffStore();

    async function fetchRoutes(){
        try{
            const token = staffStore.token;
            const res = await axios.get("http://localhost:5001/api/staff/assigned-treks",{
                headers:{Authorization:`Bearer ${token}`}
            });
            routes.value = res.data.data
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchRoutes
    )
</script>