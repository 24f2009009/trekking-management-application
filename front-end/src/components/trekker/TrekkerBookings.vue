<template>
    <div class="fade-in">
        
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4 gap-3">
            
            <div class="d-flex flex-wrap align-items-center gap-3">
                <h3 class="text-success fw-bold mb-0">
                    <span class="me-2">🎒</span> My Bookings
                </h3>
                
                <button @click="downloadReport" 
                        class="btn btn-sm btn-outline-success rounded-pill d-flex align-items-center gap-2 shadow-sm"
                        :disabled="isDownloading">
                    
                    <span v-if="isDownloading" class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span>
                    ✉️
                    <span class="fw-bold">{{ isDownloading ? 'Sending Email...' : 'Email My Report' }}</span>
                </button>
            </div>
            
            <div class="btn-group shadow-sm" role="group" aria-label="Booking Status Filter">
                <button type="button" class="btn rounded-start-pill px-3 px-md-4 transition-btn" 
                        :class="status === 'booked' ? 'btn-success fw-bold' : 'btn-outline-success'" 
                        @click="status='booked'">Upcoming</button>
                
                <button type="button" class="btn px-3 px-md-4 transition-btn" 
                        :class="status === 'completed' ? 'btn-success fw-bold' : 'btn-outline-success'" 
                        @click="status='completed'">Completed</button>
                
                <button type="button" class="btn rounded-end-pill px-3 px-md-4 transition-btn" 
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
    import axios from 'axios';
    import BookingsByStatus from './BookingsByStatus.vue';
    import { useTrekkerStore } from '@/stores/trekkerStore.js';

    const status = ref("booked");
    const isDownloading = ref(false);
    
    const trekkerStore = useTrekkerStore();

    async function downloadReport() {
        isDownloading.value = true;
        try {
            const token = trekkerStore.token;
            const res = await axios.get("http://localhost:5001/api/trekker/report", {
                headers: { Authorization: `Bearer ${token}` }
            });
            
            alert(res.data.message || "A detailed report of your bookings has been sent to your registered email!");
            
        } catch (e) {
            const errorMessage = e.response?.data?.msg || "Failed to send the report. Please try again later.";
            
            if (trekkerStore.handleAuthError) {
                trekkerStore.handleAuthError(errorMessage);
            }
            
            alert(errorMessage);
            console.error("Error sending report:\n", e);
        } finally {
            isDownloading.value = false;
        }
    }
</script>

<style scoped>
.transition-btn {
    transition: all 0.2s ease-in-out;
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>