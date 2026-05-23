<template>
    <div>
        <h2>increase slots(for trek id={{props.trek_id}})</h2>
        <form @submit.prevent="increaseSlots()">
            <div>
                <label for="slots">Slots to Increase</label>
                <input type="number" name="slots" v-model.number="slots" required>
            </div>
            <button type="submit">Confirm</button>
        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import { useRouter } from 'vue-router';
    import axios from 'axios';

    const slots = ref(null);
    
    const router = useRouter();

    const props = defineProps({
        trek_id:Number,
    });

    async function increaseSlots(){
        try{
            const token = localStorage.getItem("staff_token");
            const res = await axios.patch("http://localhost:5001/api/staff/treks",{slots:slots.value,trek_id:props.trek_id},{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.message)
            router.replace("/staff");
        }
        catch(e){
            console.log("error occured while increasing slots\n",e);
        }
    }

</script>