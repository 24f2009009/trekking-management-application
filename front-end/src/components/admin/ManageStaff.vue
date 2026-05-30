<template>
    <div>
        <h2>manage staff</h2>
        <form @submit.prevent="filterStaff()">
            <div>
                <label for="id">Filter by staff id</label>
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
                    <th>Staff ID</th>
                    <th>Name</th>
                    <th>Email</th>
                    <th>Phone</th>
                    <th>Active Assignments</th>
                    <th>Status</th>
                    <th>Update</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="staff in filteredStaffs" :key="staff.staff_id">
                    <td>{{ staff.staff_id }}</td>
                    <td>{{ staff.name }}</td>
                    <td>{{ staff.email }}</td>
                    <td>{{ staff.phone }}</td>
                    <td>{{ staff.active_assignments }}</td>
                    <td>{{ staff.status }}</td>
                    <td><button @click="updateStaff(staff)">Update Details</button></td>
                </tr>
            </tbody>
        </table>
        <div v-if="toUpdate">
            <UpdateStaff :form="form" :key="form.staff_id"></UpdateStaff>
        </div>
    </div>
</template>


<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import UpdateStaff from './UpdateStaff.vue';
    import { useAdminStore } from '@/stores/adminStore.js';

    let staffs = ref([]);
    let filteredStaffs = ref([]);

    const filterKeys = ref({
        name:"",
        id:null
    });

    const toUpdate = ref(false);

    const form = ref({
        staff_id:null,
        email:"",
        name:"",
        phone:"",
        status:""
    });

    function filterStaff(){
        const name = filterKeys.value.name.trim().toLowerCase() 
        const id = filterKeys.value.id 

        const hasName = name !== "";
        const hasId = id !== null && id !== "";

        filteredStaffs.value = staffs.value.filter((s) => {
            
            const matchName = !hasName ||
                s.name.toLowerCase().includes(name);

            const matchId = !hasId ||
                s.staff_id === id;

            return matchName && matchId;
        })
    }
    
    function updateStaff(staff){
        toUpdate.value = true;
        form.value.staff_id = staff.staff_id;
        form.value.email = staff.email;
        form.value.name = staff.name;
        form.value.phone = staff.phone;
        form.value.status = staff.status;
    }

    const adminStore = useAdminStore();

    async function fetchStaff(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin/staff/all",{
                headers:{Authorization:`Bearer ${token}`}
            });
            staffs.value = res.data.data;
            filteredStaffs.value = res.data.data;
            console.log("staffs fetched with success");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchStaff,
    )
</script>