<template>
    <div>
        <h2>bookings (for trek id={{ props.trek_id }})</h2>
        <table>
            <thead>
                <tr>
                    <th>Booking Id</th>
                    <th>Trek Id</th>
                    <th>Trekker Name</th>
                    <th>Trekker Email</th>
                    <th>Trekker Phone</th>
                    <th>Booking Date</th>
                    <th>Booking Status</th>
                    <th>Payment Status</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="booking in bookings" :key="booking.booking_id">
                    <td>{{ booking.booking_id }}</td>
                    <td>{{ booking.trek_id }}</td>
                    <td>{{ booking.trekker_name }}</td>
                    <td>{{ booking.trekker_email }}</td>
                    <td>{{ booking.trekker_phone }}</td>
                    <td>{{ booking.booking_date }}</td>
                    <td>{{ booking.booking_status }}</td>
                    <td>{{ booking.booking_payment_status }}</td>
                </tr>
            </tbody>
        </table>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import { useAdminStore } from '@/stores/adminStore';

    const props = defineProps({
        trek_id:Number,
    })

    const bookings = ref([]);

    const adminStore = useAdminStore();
    
    async function fetchBookings(){
        try{
            const token = adminStore.token;
            const res = await axios.get(`http://localhost:5001/api/admin/bookings/${props.trek_id}`,{
                headers:{Authorization:`Bearer ${token}`}
            });
            bookings.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchBookings,
    )
</script>