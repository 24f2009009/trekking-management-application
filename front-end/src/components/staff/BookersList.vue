<template>
    <div class="fade-in">
        
        <p class="text-muted small mb-3">
            Viewing roster for Trek ID: <span class="fw-bold text-dark">#{{ props.trek_id }}</span>
        </p>

        <div v-if="bookers.length === 0" class="text-center p-4 bg-light rounded-4 border mb-3">
            <div class="fs-3 mb-2">⛺</div>
            <p class="text-muted mb-0 small">No bookings found for this trek yet.</p>
        </div>

        <div class="d-flex flex-column gap-3 max-height-scroll pe-2">
            
            <div v-for="booker in bookers" :key="booker.booking_id" 
                 class="card border border-success-subtle rounded-4 shadow-sm roster-card">
                
                <div class="card-body p-3">
                    
                    <div class="d-flex justify-content-between align-items-start mb-2">
                        <div>
                            <h6 class="fw-bold mb-0 text-dark">{{ booker.trekker_name }}</h6>
                            <p class="text-muted small mb-0">{{ booker.trekker_phone }}</p>
                        </div>
                        <span class="badge rounded-pill" :class="statusBadgeClass(booker.booking_status)">
                            {{ booker.booking_status.toUpperCase() }}
                        </span>
                    </div>

                    <a :href="'mailto:' + booker.trekker_email" class="text-success small text-decoration-none d-block mb-3">
                        ✉️ {{ booker.trekker_email }}
                    </a>
                    
                    <div class="d-flex justify-content-between align-items-end pt-2 border-top">
                        <div>
                            <p class="text-muted small mb-1" style="font-size: 0.7rem;">BOOKED ON</p>
                            <p class="fw-bold small mb-0">{{ formatDate(booker.booking_date) }}</p>
                        </div>
                        
                        <div class="text-end">
                            <span class="badge mb-2 d-block" :class="paymentBadgeClass(booker.payment_status)">
                                Pay: {{ booker.payment_status }}
                            </span>
                            
                            <button v-if="booker.payment_status == 'pending' && booker.booking_status == 'booked'"
                            @click="confirmPayment(booker.booking_id)" 
                            class="btn btn-sm btn-outline-success rounded-pill px-3 py-1 me-1 fw-bold cancel-btn">
                                Payment Done
                            </button>
                            
                            <button v-if="booker.booking_status === 'booked'" 
                                    @click="cancelBooking(booker.booking_id)" 
                                    class="btn btn-sm btn-outline-danger rounded-pill px-3 py-1 fw-bold cancel-btn">
                                Cancel
                            </button>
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
    import { useStaffStore } from '@/stores/staffStore';

    const props = defineProps({
        trek_id:Number,
    })

    const bookers = ref([]);

    const staffStore = useStaffStore();

    function statusBadgeClass(status) {
        if (!status) return 'bg-secondary';
        const s = status.toLowerCase();
        if (s === 'booked') return 'bg-primary';
        if (s === 'completed') return 'bg-success';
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

    const formatDate = (dateStr) => {
        return new Date().toLocaleString("en-In",{
            timeZone:"Asia/Kolkata",
            dateStyle:"medium",
            timeStyle:"short"
        })
    }

    async function confirmPayment(id){
        if(!confirm("Are you sure you want to mark payment done?")) return;

        try {
            const token = staffStore.token;
            const res = await axios.patch("http://localhost:5001/api/staff/payment-done", { booking_id: id }, {
                headers: { Authorization: `Bearer ${token}` }
            });
            alert(res.data.msg);
            fetchBookers();
        }
        catch(e) {
            const errorMessage = e.response?.data?.msg || "";
            staffStore.handleAuthError(errorMessage);
            console.log(`${errorMessage}\n`, e);
        }
    }

    async function cancelBooking(id){
        if(!confirm("Are you sure you want to cancel this booking?")) return;

        try {
            const token = staffStore.token;
            const res = await axios.patch("http://localhost:5001/api/staff/cancel-booking", { booking_id: id }, {
                headers: { Authorization: `Bearer ${token}` }
            });
            alert(res.data.msg);
            
            fetchBookers();
        }
        catch(e) {
            const errorMessage = e.response?.data?.msg || "";
            staffStore.handleAuthError(errorMessage);
            console.log(`${errorMessage}\n`, e);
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

.cancel-btn {
    font-size: 0.75rem;
}

.fade-in {
    animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>