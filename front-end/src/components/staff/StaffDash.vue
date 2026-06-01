<template>
    <div>
        <h2>staff dash</h2>
        <h2>Registered Users = {{ home_data.total_registered_users }}</h2>
        <button @click="staffStore.logout()">Logout</button><br>
        <router-link to="/staff/assigned-trek-routes">Assigned Routes</router-link><br> <!--check done-->
        <router-link to="/staff/update-trek-status">Update Trek Status</router-link><br> <!--check done-->
        <router-view></router-view>
    </div>
</template>

<script setup>
    import { onMounted,ref } from 'vue';
    import axios from 'axios';
    import { useStaffStore } from '@/stores/staffStore';

    const staffStore = useStaffStore();
    
    const home_data = ref({});

    async function fetchHomeData(){
        try{
            const token = staffStore.token;
            const res = await axios.get("http://localhost:5001/api/staff",{
                headers:{Authorization:`Bearer ${token}`}
            });
            home_data.value = res.data.data
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchHomeData,
    )
</script>