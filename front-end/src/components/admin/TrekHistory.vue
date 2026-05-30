<template>
    <div>
        <h2>trek history</h2>
        <table>
            <thead>
                <tr>
                    <th>Trek Id</th>
                    <th>Route Name</th>
                    <th>Location</th>
                    <th>Total Hours</th>
                    <th>Difficulty</th>
                    <th>Max Slots</th>
                    <th>Total Cost</th>
                    <th>Creator Name</th>
                    <th>Creator Email</th>
                    <th>Creator Phone</th>
                    <th>Status</th>
                    <th>Bookings</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="trek in treks" :key="trek.trek_id">
                    <td>{{ trek.trek_id }}</td>
                    <td>{{ trek.name }}</td>
                    <td>{{ trek.location }}</td>
                    <td>{{ trek.total_hours }}</td>
                    <td>{{ trek.difficulty }}</td>
                    <td>{{ trek.max_slots }}</td>
                    <td>{{ trek.total_cost }}</td>
                    <td>{{ trek.creator_name }}</td>
                    <td>{{ trek.creator_email }}</td>
                    <td>{{ trek.creator_phone }}</td>
                    <td>{{ trek.status }}</td>
                    <td><button @click="Bookings(trek.trek_id)">Bookings</button></td>
                </tr>
            </tbody>
        </table>
        <div v-if="seeBooking">
            <SeeBookings :trek_id="trek_id" :key="trek_id"></SeeBookings>
        </div>
    </div>
</template>


<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import SeeBookings from './SeeBookings.vue';
    import { useAdminStore } from '@/stores/adminStore.js';


    const treks = ref([]);
    const seeBooking = ref(false);
    const trek_id = ref(null);

    function Bookings(id){
        trek_id.value = id;
        seeBooking.value = true;
    }

    const adminStore = useAdminStore();
    
    async function fetchTreks(){
        try{
            const token = adminStore.token;
            const res  = await axios.get("http://localhost:5001/api/admin/treks/closed,completed",{
                headers:{Authorization:`Bearer ${token}`}
            });
            treks.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchTreks,
    )
</script>