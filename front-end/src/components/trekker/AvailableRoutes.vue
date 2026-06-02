<template>
    <div>
        <h2>all routes available</h2>
        <form @submit.prevent="filterRoutes()">
            <div>
                <label for="name">Filter by route name</label>
                <input type="text" name="name" v-model="filterKeys.name">
            </div>
            <div>
                <label for="hours">Filter by total hours(<=)</label>
                <input type="number" name="hours" v-model="filterKeys.total_hours">
            </div>
            <div>
                <label for="difficulty">Filter by difficulty</label>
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
                    <th>Browse</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="route in filteredRoutes" :key="route.route_id">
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
            <BookTreks :route_id="route_id" :key="route_id"></BookTreks>
        </div>
    </div>
</template>


<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import BookTreks from './BookTreks.vue';
    import { useTrekkerStore } from '@/stores/trekkerStore.js';

    const allRoutes = ref([]);
    const filteredRoutes = ref([]);
    const route_id = ref(null);
    const toBookTrek = ref(false);

    const filterKeys = ref({
        name:"",
        total_hours:null,
        difficulty:""
    });

    function filterRoutes(){
        const name = filterKeys.value.name.trim().toLowerCase();
        const total_hours = filterKeys.value.total_hours;
        const difficulty = filterKeys.value.difficulty.trim().toLowerCase();

        const hasName = name !== "";
        const hasHours = total_hours !== null && total_hours !== "";
        const hasDifficulty = difficulty !== ""

        filteredRoutes.value = allRoutes.value.filter((r) => {
            const matchName = 
                !hasName || r.name.toLowerCase().includes(name);
            
            const matchHours = 
                !hasHours || r.total_hours <= total_hours
            
            const matchDifficulty = 
                !hasDifficulty || r.difficulty.toLowerCase().includes(difficulty);
            
            return matchName && matchHours && matchDifficulty;
        })
    }
    
    function BookTrek(id){
        route_id.value = id;
        toBookTrek.value = true;
    }

    const trekkerStore = useTrekkerStore();

    async function fetchRoutes(){
        try{
            const token = trekkerStore.token;
            const res = await axios.get("http://localhost:5001/api/trekker/trek-routes",{
                headers:{Authorization:`Bearer ${token}`}
            });
            allRoutes.value = res.data.data;
            filteredRoutes.value = res.data.data;
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchRoutes
    )
</script>