<template>
    <div>
        <h2>bookers list(for trek id={{ props.trek_id }})</h2>
        <table>
            <thead>
                <tr>
                    <th>Name</th>
                    <th>Email</th>
                    <th>Phone</th>
                    <th>Booking Date</th>
                    <th>Booking Status</th>
                    <th>Payment Status</th>
                    <th>Cancel Booking</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="booker in bookers" :key="booker.booking_id">
                    <td>{{ booker.trekker_name }}</td>
                    <td>{{ booker.trekker_email }}</td>
                    <td>{{ booker.trekker_phone }}</td>
                    <td>{{ booker.booking_date }}</td>
                    <td>{{ booker.booking_status }}</td>
                    <td>{{ booker.payment_status }}</td>
                    <td v-if="booker.booking_status='booked'">
                        <button @click="cancelBooking(booker.booking_id)">Cancel</button>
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
    import { useStaffStore } from '@/stores/staffStore';

    const router = useRouter();

    const props = defineProps({
        trek_id:Number,
    })

    const bookers = ref([]);

    const staffStore = useStaffStore();

    async function cancelBooking(id){
        try{
            const token = staffStore.token;
            const res = await axios.patch("http://localhost:5001/api/staff/cancel-booking",{booking_id:id},{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.msg);
            router.replace("/staff");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";
            
            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }
    
    async function fetchBookers(){
        try{
            const token = staffStore.token;
            const res = await axios.get(`http://localhost:5001/api/staff/bookings/${props.trek_id}`,{
                headers:{Authorization:`Bearer ${token}`}
            });
            bookers.value = res.data.data;
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";
            
            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchBookers,
    )
</script>