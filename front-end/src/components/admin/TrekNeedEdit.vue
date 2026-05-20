<template>
    <div>
        <h2>edit trek with id={{props.trek_id}}</h2>
        <form @submit.prevent="commitEdit()">
            <div>
                <label for="max_slots">Max Slots</label>
                <input type="Number" name="max_slots" v-model="form.max_slots">
            </div>
            <div>
                <label for="total_cost">Total Cost</label>
                <input type="Number" name="total_cost" v-model="form.total_cost">
            </div>
            <div>
                <label for="status">Status</label>
                <select name="status" v-model="form.status">
                    <option value="approved">Approve</option>
                    <option value="closed">Close</option>
                </select>
            </div>
            <button type="submit">Make Edit</button>
        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';

    const router = useRouter();
    const props = defineProps({
        trek_id:Number,
        max_slots:Number,
        total_cost:Number
    })

    const form = ref({
        trek_id:props.trek_id,
        max_slots:props.max_slots,
        total_cost:props.total_cost,
        status:""
    })

    async function commitEdit(){
        try{
            const token = localStorage.getItem("admin_token");
            const res = await axios.patch("http://localhost:5001/api/admin/treks",form.value,{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.message);
            router.replace("/admin");
        }
        catch(e){
            console.log("error occured while making edit to the trek\n",e);
        }
    }
</script>