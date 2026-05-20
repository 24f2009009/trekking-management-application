<template>
    <div>
        <h2>plan trek(route id={{route_id}})</h2>
        <form @submit.prevent="createTrek()">
            <div>
                <label for="start_date">Start Date</label>
                <input type="datetime-local" name="start_date" v-model="form.start_date" required>
            </div>
            <div>
                <label for="max_slots">Max Slots</label>
                <input type="number" name="max_slots" v-model.number="form.max_slots" required>
            </div>
            <div>
                <label for="total_cost">Total Cost</label>
                <input type="number" name="total_cost" v-model.number="form.total_cost" required> 
            </div>
            <button type="submit">Send for Approval</button>
        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';

    const props = defineProps({
        route_id:Number
    })

    const router = useRouter();

    let form = ref({
        start_date:"",
        max_slots:null,
        total_cost:null
    })

    async function createTrek(){
        try{
            const payload = {
                route_id:props.route_id,
                start_date:new Date(form.value.start_date).toISOString(),
                max_slots:form.value.max_slots,
                total_cost:form.value.total_cost
            };
            const token = localStorage.getItem("staff_token");
            const res = await axios.post("http://localhost:5001/api/staff/treks",payload,{
                headers:{Authorization:`Bearer ${token}`}
            })
            console.log(res.data.message);
            router.replace("/staff");

        }
        catch(e){
            console.log("error occured while planning a trek\n",e);
        }
    }


</script>