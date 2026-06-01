<template>
    <div>
        <h2>Treks Pending Action</h2>
        <table>
            <thead>
                <tr>
                    <th>Trek Id</th>
                    <th>Route Name</th>
                    <th>Location</th>
                    <th>Total Hours</th>
                    <th>Total Kms</th>
                    <th>Difficulty</th>
                    <th>Start Date</th>
                    <th>End Date</th>
                    <th>Max Slots</th>
                    <th>Total Cost</th>
                    <th>Total Bookings</th>
                    <th>Status</th>
                    <th>Bookers List</th>
                    <th>Increase slots</th>
                    <th>Open</th>
                    <th>Start</th>
                    <th>Complete</th>
                    <th>Close</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="trek in treks" :key="trek.trek_id">
                    <td>{{ trek.trek_id }}</td>
                    <td>{{ trek.name }}</td>
                    <td>{{ trek.location }}</td>
                    <td>{{ trek.total_hours }}</td>
                    <td>{{ trek.total_kms }}</td>
                    <td>{{ trek.difficulty }}</td>
                    <td>{{ trek.start_date }}</td>
                    <td>{{ trek.end_date }}</td>
                    <td>{{ trek.max_slots }}</td>
                    <td>{{ trek.total_cost }}</td>
                    <td>{{ trek.total_bookings }}</td>
                    <td>{{ trek.status }}</td>
                    <td>
                        <button @click="openBookersList(trek.trek_id)">List</button>
                    </td>
                    <td v-if="['pending', 'approved', 'opened'].includes(trek.status)">
                        <button @click="increaseSlots(trek.trek_id)">Increase Slots</button>
                    </td>
                    <td v-else>
                        -NIL-
                    </td>
                    <td v-if="trek.status === 'approved'">
                        <button @click="updateTrekStatus(trek.trek_id,'opened')">Open</button>
                    </td>
                    <td v-else>
                        -NIL-
                    </td>
                    <td v-if="trek.status === 'opened'">
                        <button @click="updateTrekStatus(trek.trek_id,'started')">Start</button>
                    </td>
                    <td v-else>
                        -NIL-
                    </td>
                    <td v-if="trek.status === 'started'">
                        <button @click="updateTrekStatus(trek.trek_id,'completed')">Complete</button>
                    </td>
                    <td v-else>
                        -NIL-
                    </td>
                    <td v-if="['pending', 'approved', 'opened'].includes(trek.status)">
                        <button @click="updateTrekStatus(trek.trek_id,'closed')">Close</button>
                    </td>
                    <td v-else>
                        -NIL-
                    </td>
                </tr>
            </tbody>
        </table>
        <div v-if="seeList">
            <BookersList :trek_id="trek_id" :key="trek_id"></BookersList>
        </div>
        <div v-if="toIncreaseSlots">
            <IncreaseTrekSlots :trek_id="trek_id" :key="trek_id"></IncreaseTrekSlots>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import BookersList from './BookersList.vue';
    import IncreaseTrekSlots from './IncreaseTrekSlots.vue';
    import { useStaffStore } from '@/stores/staffStore.js';
import { errorMessages } from 'vue/compiler-sfc';

    const treks = ref([]);
    const seeList = ref(false);
    const toIncreaseSlots = ref(false);
    const trek_id = ref(null);

    function increaseSlots(id){
        toIncreaseSlots.value = true;
        trek_id.value = id;
        seeList.value = false;
    }
    
    function openBookersList(id) {
        seeList.value = true;
        trek_id.value = id;
        toIncreaseSlots.value=false;
    }

    const staffStore = useStaffStore();
    
    async function updateTrekStatus(id,status){
        try{
           const token = staffStore.token;
           const res = await axios.patch("http://localhost:5001/api/staff/treks",{
            "trek_id":id,
            "status":status
           },{
            headers:{Authorization:`Bearer ${token}`}
           });
           console.log(res.data.msg);
           fetchTreks();
        }   
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}`,e);
        }
    }
    
    async function fetchTreks(){
        try{
           const token = staffStore.token;
           const res = await axios.get("http://localhost:5001/api/staff/treks/all",{
            headers:{Authorization:`Bearer ${token}`}
           });
           treks.value = res.data.data;
           console.log(res.data.msg);
        }   
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}`,e);
        }
    }

    onMounted(
        fetchTreks
    )
</script>