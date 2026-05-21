<template>
    <div>
        <h2>all routes available</h2>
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
                    <th>Browse</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="route in routes" :id="route.route_id">
                    <td>{{ route.route_id }}</td>
                    <td>{{ route.name }}</td>
                    <td>{{ route.location }}</td>
                    <td>{{ route.total_hours }}</td>
                    <td>{{ route.total_kms }}</td>
                    <td>{{ route.description }}</td>
                    <td>{{ route.difficulty }}</td>
                    <td><button @click="BookTrek(route.route_id)">Browse</button></td>
                </tr>
            </tbody>
        </table>
        <div v-if="toBookTrek">
            <BookTreks :route_id="route_id"></BookTreks>
        </div>
    </div>
</template>


<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import BookTreks from './BookTreks.vue';

    const routes = ref([]);
    const route_id = ref(null);
    const toBookTrek = ref(false);

    function BookTrek(id){
        route_id.value = id;
        toBookTrek.value = true;
    }

    async function fetchRoutes(){
        try{
            const token = localStorage.getItem("trekker_token");
            const res = await axios.get("http://localhost:5001/api/trekker/trek-routes",{
                headers:{Authorization:`Bearer ${token}`}
            });
            routes.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            console.log("error occured while fetching routes\n",e);
        }
    }

    onMounted(
        fetchRoutes
    )
</script>