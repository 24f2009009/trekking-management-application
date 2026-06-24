<template>
    <div class="bookings-list fade-in">
        
        <div v-if="bookings.length === 0" class="text-center p-5 bg-light rounded-4 border">
            <div class="fs-1 mb-3">🏔️</div>
            <h5 class="text-muted fw-bold">No {{ props.status }} bookings found.</h5>
            <p class="text-secondary small mb-0">Time to plan your next adventure!</p>
        </div>

        <div class="row g-4">
            <div v-for="booking in bookings" :key="booking.booking_id" class="col-12 col-xl-6">
                
                <div class="card border-0 green-shadow rounded-4 h-100">
                    
                    <div class="card-header bg-white border-bottom p-3 d-flex justify-content-between align-items-center rounded-top-4">
                        <h5 class="fw-bold text-dark mb-0 text-truncate pe-3" :title="booking.route_name">
                            {{ booking.route_name }}
                        </h5>
                        <span class="badge rounded-pill px-3 py-2" :class="statusBadgeClass(booking.booking_status)">
                            {{ booking.booking_status.toUpperCase() }}
                        </span>
                    </div>
                    
                    <div class="card-body p-4">
                        <div class="row mb-3">
                            <div class="col-sm-7">
                                <p class="text-muted small mb-2">📍 {{ booking.route_location }}</p>
                                <div class="d-flex flex-wrap gap-2 mb-2">
                                    <span class="badge text-light border" :class="difficultyBadge(booking.route_difficulty)">{{ booking.route_difficulty }}</span>
                                    <span class="badge bg-light text-dark border">{{ booking.route_total_hours }} hrs</span>
                                    <span class="badge bg-light text-dark border">{{ booking.route_total_kms }} km</span>
                                </div>
                                <p class="text-secondary small mb-0 line-clamp" :title="booking.route_description">
                                    {{ booking.route_description }}
                                </p>
                            </div>
                            
                            <div class="col-sm-5 text-sm-end mt-3 mt-sm-0 d-flex flex-column justify-content-center">
                                <p class="text-muted small mb-1">Total Cost</p>
                                <h3 class="text-success fw-bold mb-2">₹{{ booking.trek_total_cost }}</h3>
                                <div>
                                    <span class="badge" :class="paymentBadgeClass(booking.booking_payment_status)">
                                        Payment: {{ booking.booking_payment_status }}
                                    </span>
                                </div>
                            </div>
                        </div>
                        
                        <hr class="text-muted opacity-25">
                        
                        <div class="d-flex justify-content-between align-items-end mt-3">
                            <div>
                                <p class="text-muted small mb-1">Trek Dates</p>
                                <p class="fw-bold mb-0 text-dark">
                                    {{ formatDate(booking.trek_start_date) }} 
                                    <span class="text-muted mx-1">to</span> 
                                    {{ formatDate(booking.trek_end_date) }}
                                </p>
                            </div>
                            <div class="text-end">
                                <p class="text-muted small mb-1">Booked On</p>
                                <p class="small text-secondary mb-0">{{ formatDate(booking.booking_date) }}</p>
                            </div>
                        </div>
                    </div>
                </div>
                
            </div>
        </div>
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

    function statusBadgeClass(status) {
        if (!status) return 'bg-secondary';
        const s = status.toLowerCase();
        if (s === 'completed') return 'bg-success';
        if (s === 'booked') return 'bg-primary';
        if (s === 'cancelled') return 'bg-danger';
        return 'bg-secondary';
    }

    function paymentBadgeClass(paymentStatus) {
        if (!paymentStatus) return 'bg-secondary';
        const p = paymentStatus.toLowerCase();
        if (p === 'paid') return 'text-bg-success';
        if (p === 'pending') return 'text-bg-warning';
        if (p === 'refunded') return 'text-bg-info';
        return 'bg-light text-dark border';
    }

    function difficultyBadge(diff) {
        if(!diff) return 'text-bg-secondary';
        const d = diff.toLowerCase();
        if (d.includes('easy')) return 'text-bg-success';
        if (d.includes('moderate')) return 'text-bg-warning';
        if (d.includes('hard') || d.includes('difficult')) return 'text-bg-danger';
        return 'text-bg-primary';
    }

    const formatDate = (dateStr) =>
        new Date(dateStr).toLocaleString("en-IN", {
            timeZone: "Asia/Kolkata",
            dateStyle: "medium",
            timeStyle: "short"
    });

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

<style scoped>
.green-shadow {
    box-shadow: 0 0.5rem 1rem rgba(25, 135, 84, 0.15) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.green-shadow:hover {
    transform: translateY(-3px);
    box-shadow: 0 1rem 2rem rgba(25, 135, 84, 0.2) !important;
}

.line-clamp {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    line-clamp: 2;
    -webkit-box-orient: vertical;  
    overflow: hidden;
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>