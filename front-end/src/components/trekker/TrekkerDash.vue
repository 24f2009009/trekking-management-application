<template>
    <div>
        <h2>Trekker Dash</h2>
        <button @click="trekkerStore.logout()">Logout</button><br>
        <router-link to="/trekker/update">Update Details</router-link><br> <!--check done-->
        <router-link to="/trekker/browse-routes">Browse Routes</router-link><br> <!--check done-->
        <router-link to="/trekker/bookings">Bookings</router-link><br> <!--check done-->
        <router-view></router-view>
    </div>
</template>


<script setup>
    import { useTrekkerStore } from '@/stores/trekkerStore';
    import axios from 'axios';
    import { onMounted } from 'vue';

    const trekkerStore = useTrekkerStore();


    async function fetchData(){
        try{
            const token = trekkerStore.token;
            const res = await axios.get("http://localhost:5001/api/trekker",{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchData,
    )
</script>