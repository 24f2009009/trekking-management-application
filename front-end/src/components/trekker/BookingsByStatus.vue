<template>
    <div>
        <h2>results(for={{props.status}})</h2>
        <table>
            <thead>
                <tr>
                    <th>Trekker Name</th>
                    <th>Trekker Email</th>
                    <th>Route Name</th>
                    <th>Route Location</th>
                    <th>Route Total Hours</th>
                    <th>Route Total Kms</th>
                    <th>Route Description</th>
                    <th>Route Difficulty</th>
                    <th>Trek Start Date</th>
                    <th>Trek End Date</th>
                    <th>Trek Total Cost</th>
                    <th>Booking Date</th>
                    <th>Booking Status</th>
                    <th>Payment Status</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="booking in bookings" :key="booking.booking_id">
                    <td>{{ booking.trekker_name }}</td> 
                    <td>{{ booking.trekker_email }}</td> 
                    <td>{{ booking.route_name }}</td> 
                    <td>{{ booking.route_location}}</td> 
                    <td>{{ booking.route_total_hours}}</td> 
                    <td>{{ booking.route_total_kms }}</td> 
                    <td>{{ booking.route_description}}</td> 
                    <td>{{ booking.route_difficulty}}</td> 
                    <td>{{ booking.trek_start_date }}</td> 
                    <td>{{ booking.trek_end_date }}</td> 
                    <td>{{ booking.trek_total_cost}}</td> 
                    <td>{{ booking.booking_date}}</td> 
                    <td>{{ booking.booking_status}}</td> 
                    <td>{{ booking.booking_payment_status}}</td> 
                </tr>
            </tbody>
        </table>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import { useTrekkerStore } from '@/stores/trekkerStore';

    const props = defineProps({
        status:String,
    })

    const bookings = ref([]);

    const trekkerStore = useTrekkerStore();

    async function fetchBookings() {
        try{
            const token = trekkerStore.token;
            const res = await axios.get(`http://localhost:5001/api/trekker/bookings/${props.status}`,{
                headers:{Authorization:`Bearer ${token}`}
            });
            bookings.value = res.data.data;
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchBookings,
    )
</script>