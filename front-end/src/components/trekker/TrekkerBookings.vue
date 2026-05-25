<template>
    <div>
        <h2>bookings</h2>
        <button @click="status='booked'">Booked</button>
        <button @click="status='completed'">Completed</button>
        <button @click="status='cancelled'">Cancelled</button>
    </div>
    <div>
        <BookingsByStatus :status="status" :key="status"></BookingsByStatus>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import BookingsByStatus from './BookingsByStatus.vue';

    const status = ref("booked");
</script>