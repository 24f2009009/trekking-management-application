<template>
    <div>
        <h2>manage trekkers</h2>
        <form @submit.prevent="filterTrekkers()">
            <div>
                <label for="id">Filter by Id</label>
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
                    <th>Trekker Id</th>
                    <th>Trekker Name</th>
                    <th>Trekker Email</th>
                    <th>Trekekr Phone</th>
                    <th>Trekker Status</th>
                    <th>Change Status</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="trekker in filteredTrekkers" :key="trekker.trekker_id">
                    <td>{{ trekker.trekker_id }}</td>
                    <td>{{ trekker.name }}</td>
                    <td>{{ trekker.email }}</td>
                    <td>{{ trekker.phone }}</td>
                    <td>{{ trekker.status }}</td>
                    <td>
                        <form @submit.prevent="changeStatus(trekker.trekker_id,trekker.status)">
                            <div>
                                <label for="status">Change Status</label>
                                <select name="status" v-model="trekker.status">
                                    <option value="active">Active</option>
                                    <option value="inactive">Inactive</option>
                                    <option value="blacklisted">Blacklist</option>
                                </select>
                            </div>
                            <button type="submit">Confirm</button>
                        </form>
                    </td>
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
    const allTrekkers = ref([]);
    const filteredTrekkers = ref([]);
    const filterKeys = ref({
        id:null,
        name:""
    });

    const status = ref("");

    const adminStore = useAdminStore();

    async function changeStatus(id,s){
        status.value = s;
        try{
            const token = adminStore.token;
            const res = await axios.patch("http://localhost:5001/api/admin/trekkers",
                {trekker_id:id,status:status.value},{
                    headers:{Authorization:`Bearer ${token}`}
                }
            );
            console.log(res.data.message);
            router.replace("/admin");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }
    
    function filterTrekkers(){
        const name = filterKeys.value.name.trim().toLowerCase();
        const id = filterKeys.value.id;

        const hasId = id != null && id !== "";
        const hasName = name !== "";

        filteredTrekkers.value = allTrekkers.value.filter((t) => {

            const matchId =
                !hasId || t.trek_id === id;

            const matchName =
                !hasName ||
                t.name.toLowerCase().includes(name);

            return matchId && matchName;
            });
        }

    
    async function fetchTrekkers(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/trekkers",{
                headers:{Authorization:`Bearer ${token}`}
            });
            allTrekkers.value = res.data.data;
            filteredTrekkers.value = res.data.data;
            console.log(res.data.message);
        }   
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchTrekkers
    )
</script>