<template>
    <div>
        <h2>avaiable treks to book</h2>
        <table>
            <thead>
                <tr>
                    <th>Trek Id</th>
                    <th>Route Id</th>
                    <th>Start Date</th>
                    <th>End Date</th>
                    <th>Available Slots</th>
                    <th>Total Cost</th>
                    <th>Book</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="trek in treks" :id="trek.trek_id">
                    <td>{{ trek.trek_id }}</td>
                    <td>{{ trek.route_id }}</td>
                    <td>{{ trek.start_date }}</td>
                    <td>{{ trek.end_date }}</td>
                    <td>{{ trek.available_slots }}</td>
                    <td>{{ trek.total_cost }}</td>
                    <td><button @click="toPay=true; trek_id=trek.trek_id">Book</button></td>
                </tr>
            </tbody>
        </table>
        <div v-if="toPay">
            <form @submit.prevent="commitBooking()">
                <div>
                    <label for="pay">Payment Status</label>
                    <select name="pay" v-model="payment_status">
                        <option value="paid">Pay Now</option>
                        <option value="pending">Pay Later</option>
                    </select>
                </div>
                <button type="submit">Confirm</button>
            </form>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted, watch } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import { useTrekkerStore } from '@/stores/trekkerStore';

    const router = useRouter();

    const props = defineProps({
        route_id:Number
    })
    
    const treks = ref([]);
    const toPay = ref(false);
    const trek_id = ref(null);
    const payment_status = ref("");

    const trekkerStore = useTrekkerStore();

    async function commitBooking(){
        try{
            const token = trekkerStore.token;
            const res = await axios.post("http://localhost:5001/api/trekker/bookings",
                {trek_id:trek_id.value,payment_status:payment_status.value},
                {headers:{Authorization:`Bearer ${token}`}}
            )
            console.log(res.data.msg);
            router.replace("/trekker");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    async function fetchTreks(){
        try{
            const token = trekkerStore.token;
            const res = await axios.get(`http://localhost:5001/api/trekker/treks/${props.route_id}`,{
                headers:{Authorization:`Bearer ${token}`}
            });
            treks.value = res.data.data;
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchTreks
    )
</script>