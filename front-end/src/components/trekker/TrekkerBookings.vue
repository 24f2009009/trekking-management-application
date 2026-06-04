<template>
    <div class="fade-in">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4 gap-3">
            <h3 class="text-success fw-bold mb-0">
                <span class="me-2">🎒</span> My Bookings
            </h3>
            
            <div class="btn-group shadow-sm" role="group" aria-label="Booking Status Filter">
                <button type="button" class="btn rounded-start-pill px-4" 
                        :class="status === 'booked' ? 'btn-success fw-bold' : 'btn-outline-success'" 
                        @click="status='booked'">Upcoming</button>
                
                <button type="button" class="btn px-4" 
                        :class="status === 'completed' ? 'btn-success fw-bold' : 'btn-outline-success'" 
                        @click="status='completed'">Completed</button>
                
                <button type="button" class="btn rounded-end-pill px-4" 
                        :class="status === 'cancelled' ? 'btn-success fw-bold' : 'btn-outline-success'" 
                        @click="status='cancelled'">Cancelled</button>
            </div>
        </div>

        <div class="booking-content transition-col">
            <BookingsByStatus :status="status" :key="status"></BookingsByStatus>
        </div>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import BookingsByStatus from './BookingsByStatus.vue';

    const status = ref("booked");
</script>

<style scoped>
.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>