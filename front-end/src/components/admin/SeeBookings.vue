<template>
    <div class="fade-in">
        
        <p class="text-muted small mb-3">
            Viewing historical roster for Trek ID: <span class="fw-bold text-dark">#{{ props.trek_id }}</span>
        </p>

        <div v-if="bookings.length === 0" class="text-center p-4 bg-light rounded-4 border mb-3">
            <div class="fs-3 mb-2">⛺</div>
            <p class="text-muted mb-0 small">No bookings were found for this historical trek.</p>
        </div>

        <div class="d-flex flex-column gap-3 max-height-scroll pe-2">
            
            <div v-for="booking in bookings" :key="booking.booking_id" 
                 class="card border border-success-subtle rounded-4 shadow-sm roster-card">
                
                <div class="card-body p-3">
                    
                    <div class="d-flex justify-content-between align-items-start mb-2">
                        <div>
                            <h6 class="fw-bold mb-0 text-dark">{{ booking.trekker_name }}</h6>
                            <p class="text-muted small mb-0">Booking #{{ booking.booking_id }}</p>
                        </div>
                        <span class="badge rounded-pill" :class="statusBadgeClass(booking.booking_status)">
                            {{ booking.booking_status.toUpperCase() }}
                        </span>
                    </div>

                    <div class="d-flex flex-column gap-1 mb-3">
                        <a :href="'mailto:' + booking.trekker_email" class="text-muted small text-decoration-none hover-success">
                            ✉️ {{ booking.trekker_email }}
                        </a>
                        <a :href="'tel:' + booking.trekker_phone" class="text-muted small text-decoration-none hover-success">
                            📞 {{ booking.trekker_phone }}
                        </a>
                    </div>
                    
                    <div class="d-flex justify-content-between align-items-end pt-2 border-top">
                        <div>
                            <p class="text-muted small mb-1" style="font-size: 0.7rem;">BOOKING PLACED</p>
                            <p class="fw-bold small mb-0">{{ formatDate(booking.booking_date) }}</p>
                        </div>
                        
                        <div class="text-end">
                            <span class="badge" :class="paymentBadgeClass(booking.booking_payment_status)">
                                Payment: {{ booking.booking_payment_status }}
                            </span>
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
    import { useAdminStore } from '@/stores/adminStore';

    const props = defineProps({
        trek_id:Number,
    })

    const bookings = ref([]);

    function statusBadgeClass(status) {
        if (!status) return 'bg-secondary';
        const s = status.toLowerCase();
        if (s === 'completed') return 'bg-dark';     
        if (s === 'cancelled') return 'bg-danger';   
        if (s === 'booked') return 'bg-success';     
        return 'bg-secondary';
    }

    function paymentBadgeClass(paymentStatus) {
        if (!paymentStatus) return 'bg-secondary';
        const p = paymentStatus.toLowerCase();
        if (p === 'paid') return 'text-bg-success';
        if (p === 'refunded') return 'text-bg-info';
        if (p === 'pending') return 'text-bg-warning';
        return 'bg-light text-dark border';
    }

    const formatDate = (date) => {
        return new Date(date).toLocaleString("en-IN",{
            timeZone:"Asia/Kolkata",
            dateStyle:"medium",
            timeStyle:"short"
        });
    };

    const adminStore = useAdminStore();
    
    async function fetchBookings(){
        try{
            const token = adminStore.token;
            const res = await axios.get(`http://localhost:5001/api/admin/bookings/${props.trek_id}`,{
                headers:{Authorization:`Bearer ${token}`}
            });
            bookings.value = res.data.data;
            console.log(res.data.msg);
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

<style scoped>
.max-height-scroll {
    max-height: 60vh;
    overflow-y: auto;
}

.max-height-scroll::-webkit-scrollbar {
    width: 6px;
}
.max-height-scroll::-webkit-scrollbar-track {
    background: #f1f1f1; 
    border-radius: 4px;
}
.max-height-scroll::-webkit-scrollbar-thumb {
    background: #c1c1c1; 
    border-radius: 4px;
}
.max-height-scroll::-webkit-scrollbar-thumb:hover {
    background: #a8a8a8; 
}

.roster-card {
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.roster-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 0.25rem 0.75rem rgba(25, 135, 84, 0.15) !important;
}

.hover-success:hover {
    color: #198754 !important;
}

.fade-in {
    animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>