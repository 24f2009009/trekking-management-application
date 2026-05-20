<template>
    <div>
        <h2>treks for approval</h2>
        <table>
            <thead>
                <tr>
                    <th>Trek Id</th>
                    <th>Route Name</th>
                    <th>Route Location</th>
                    <th>Total Hours</th>
                    <th>Difficulty</th>
                    <th>Max Slots</th>
                    <th>Total Cost</th>
                    <th>Creator Name</th>
                    <th>Creator Email</th>
                    <th>Creator Phone</th>
                    <th>Approve</th>
                    <th>Close</th>
                    <th>Make Edits</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="trek in treks" :id="trek.trek_id">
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
                    <td><button @click="commitEdit('approved',trek.trek_id)">Approve</button></td>
                    <td><button @click="commitEdit('closed',trek.trek_id)">Close</button></td>
                    <td><button @click="makeEdit(trek.trek_id,trek.max_slots,trek.total_cost)">Edit</button></td>
                </tr>
            </tbody>
        </table>
        <div v-if="toEdit">
            <TrekNeedEdit :trek_id="trek_id" :max_slots="max_slots" :total_cost="total_cost"></TrekNeedEdit>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import TrekNeedEdit from './TrekNeedEdit.vue';

    const router = useRouter();

    const treks = ref([]);

    const trek_id = ref(null);
    const max_slots = ref(null);
    const total_cost = ref(null);
    const toEdit = ref(false);

    function makeEdit(id,slots,cost){
        trek_id.value = id;
        max_slots.value = slots;
        total_cost.value = cost;
        toEdit.value = true;
    }

     async function fetchTreksNeedApproval(){
        try{
            const token = localStorage.getItem("admin_token");
            const res = await axios.get("http://localhost:5001/api/admin/treks/pending",{
                headers:{Authorization:`Bearer ${token}`}
            });
            treks.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            console.log("error occured while fetching treks\n",e);
        }
     }

     async function commitEdit(status,id){
        try{
            const token = localStorage.getItem("admin_token");
            const res = await axios.patch("http://localhost:5001/api/admin/treks",{trek_id:id,status:status},{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.message);
            router.replace("/admin");
        }
        catch(e){
            console.log("error occured while making approving/closing the trek\n",e);
        }
    }

     onMounted(
        fetchTreksNeedApproval
     )

</script>