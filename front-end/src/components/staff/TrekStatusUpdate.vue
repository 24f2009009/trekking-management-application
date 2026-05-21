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
                    <th>Status</th>
                    <th>Open</th>
                    <th>Close</th>
                    <th>Complete</th>
                    <th>Start</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="trek in treks" :id="trek.trek_id">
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
                    <td>{{ trek.status }}</td>
                    <td><button @click="updateTrekStatus(trek.trek_id,'opened')">Open</button></td>
                    <td><button @click="updateTrekStatus(trek.trek_id,'closed')">Close</button></td>
                    <td><button @click="updateTrekStatus(trek.trek_id,'completed')">Complete</button></td>
                    <td><button @click="updateTrekStatus(trek.trek_id,'started')">Start</button></td>
                </tr>
            </tbody>
        </table>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';

    const treks = ref([]);

    async function updateTrekStatus(id,status){
        try{
           const token = localStorage.getItem("staff_token") ;
           const res = await axios.patch("http://localhost:5001/api/staff/treks",{
            "trek_id":id,
            "status":status
           },{
            headers:{Authorization:`Bearer ${token}`}
           });
           console.log(res.data.message);
           fetchTreks();
        }   
        catch(e){
            console.log("error occured while updating trek status\n",e);
        }
    }
    
    async function fetchTreks(){
        try{
           const token = localStorage.getItem("staff_token") ;
           const res = await axios.get("http://localhost:5001/api/staff/treks/approved",{
            headers:{Authorization:`Bearer ${token}`}
           });
           treks.value = res.data.data;
           console.log(res.data.message);
        }   
        catch(e){
            console.log("error occured while fetching treks by status\n",e);
        }
    }

    onMounted(
        fetchTreks
    )
</script>