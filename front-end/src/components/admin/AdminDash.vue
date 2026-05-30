<template>
    <div>
        <h2>Admin Dash</h2>
        <h3>Total Treks = {{ data.total_treks }}</h3>
        <h3>Total Staff = {{ data.total_staff }}</h3>
        <h3>Total Trekkers = {{ data.total_trekkers }}</h3>
        <h3>Total Bookings = {{ data.total_bookings }}</h3>
        <button @click="adminStore.logout()">Logout</button><br>
        <router-link to="/admin/add-staff">Add Staff</router-link><br> <!--check done-->
        <router-link to="/admin/add-trek-route">Add Trek Route</router-link><br> <!--check done-->
        <router-link to="/admin/assign-treks">Assign Treks</router-link><br> <!--check done-->
        <router-link to="/admin/approve-treks">Approve Treks</router-link><br> <!--check done-->
        <router-link to="/admin/manage-trekkers">Manage Trekkers</router-link><br> <!--check done-->
        <router-link to="/admin/manage-treks">Manage All Treks</router-link><br> <!--check done-->
        <router-link to="/admin/manage-staffs">Manage Staff</router-link><br> <!--check done-->
        <router-link to="/admin/manage-routes">Manage Routes</router-link><br> <!--check done-->
        <router-link to="/admin/trek-history">Trek History</router-link> <!--check done-->
        <router-view></router-view>
    </div>
</template>


<script setup>
    import axios from 'axios';
    import { ref,onMounted } from 'vue';
    import { useAdminStore } from '@/stores/adminStore';

    const adminStore = useAdminStore();

    const data = ref({});

    async function fetchData(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin",{
                headers:{Authorization:`Bearer ${token}`}
            });
            data.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";
            
            adminStore.handleAuthError(errorMessage);
            
            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchData,
    )
</script>