<template>
    <div>
        <h2>treks for approval</h2>
        <form @submit.prevent="filterTreks()">
            <div>
                <label for="id">Filter by trek id</label>
                <input type="number" name="id" v-model.number="filterKeys.id">
            </div>
            <div>
                <label for="name">Filter by Name</label>
                <input type="text" name="name" v-model="filterKeys.name">
            </div>
            <button type="submit">Filter</button>
        </form>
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
                    <th>Status</th>
                    <th>Close</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="trek in filteredTreks" :key="trek.trek_id">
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
                    <td v-if="trek.status === 'pending' || trek.status === 'approved' || trek.status === 'opened'">
                        <button @click="commitEdit('closed',trek.trek_id)">Close</button>
                    </td>
                    <td v-else>-NIL-</td>
                </tr>
            </tbody>
        </table>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import { useAdminStore } from '@/stores/adminStore';

    const router = useRouter();

    const treks = ref([]);
    const filteredTreks = ref([]);
    const filterKeys = ref({
        id:null,
        name:""
    });

    function filterTreks() {
        const name = filterKeys.value.name.trim().toLowerCase();
        const id = filterKeys.value.id;

        const hasId = id != null && id !== "";
        const hasName = name !== "";

        filteredTreks.value = treks.value.filter((t) => {

            const matchId =
                !hasId || t.trek_id === id;

            const matchName =
                !hasName ||
                t.name.toLowerCase().includes(name);

            return matchId && matchName;
            });
    }
    
    const adminStore = useAdminStore();
    
    async function fetchAllTreks(){
        try{
            const token =adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/treks/all",{
                headers:{Authorization:`Bearer ${token}`}
            });
            treks.value = res.data.data;
            filteredTreks.value = res.data.data
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
     }

    async function commitEdit(status,id){
        try{
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/treks",{trek_id:id,status:status},{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.message);
            router.replace("/admin");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchAllTreks
    )
</script>