<template>
    <div class="book-treks-container">
        
        <div v-if="!toPay" class="dates-list fade-in">
            <h6 class="text-muted mb-3">Select a departure date:</h6>
            
            <div v-if="treks.length === 0" class="text-center p-4 bg-light rounded-4 border">
                <p class="text-muted mb-0">No scheduled dates available for this route.</p>
            </div>

            <div class="d-flex flex-column gap-3">
                <div v-for="trek in treks" :key="trek.trek_id" 
                     class="card border border-success-subtle rounded-4 shadow-sm date-card">
                    <div class="card-body p-3">
                        
                        <div class="d-flex justify-content-between align-items-center mb-2">
                            <h6 class="fw-bold mb-0 text-dark">
                                🗓️ {{ formatDate(trek.start_date) }} <span class="text-muted mx-1">to</span> {{ formatDate(trek.end_date) }}
                            </h6>
                            <span class="badge bg-success-subtle text-success rounded-pill px-2 py-1">
                                {{ trek.available_slots }} slots left
                            </span>
                        </div>
                        
                        <hr class="text-muted opacity-25 my-2">
                        
                        <div class="d-flex justify-content-between align-items-center mt-2">
                            <div class="text-success fw-bold fs-5">
                                ₹{{ trek.total_cost }}
                            </div>
                            <button @click="selectTrek(trek)" 
                                    class="btn btn-sm btn-success rounded-pill px-4 fw-bold shadow-sm">
                                Book
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div v-else class="checkout-form slide-in">
            <button class="btn btn-link text-success p-0 mb-3 text-decoration-none fw-bold" @click="cancelBooking">
                &larr; Back to dates
            </button>

            <div class="card bg-success text-white rounded-4 border-0 mb-4 shadow-sm">
                <div class="card-body p-3">
                    <p class="small mb-1 text-white-50">Selected Dates</p>
                    <h6 class="fw-bold mb-2">{{ formatDate(selectedTrek?.start_date) }} to {{ formatDate(selectedTrek?.end_date) }}</h6>
                    <div class="d-flex justify-content-between align-items-end mt-3">
                        <span class="small text-white-50">Total Amount</span>
                        <span class="fs-4 fw-bold">₹{{ selectedTrek?.total_cost }}</span>
                    </div>
                </div>
            </div>

            <form @submit.prevent="commitBooking">
                <div class="mb-4">
                    <label class="form-label fw-bold text-dark small">Payment Options</label>
                    <select class="form-select form-select-lg rounded-3 fs-6" v-model="payment_status" required>
                        <option value="" disabled>Select how you want to pay...</option>
                        <option value="paid">Pay Now (Credit/Debit)</option>
                        <option value="pending">Pay Later (At Basecamp)</option>
                    </select>
                </div>
                
                <button type="submit" class="btn btn-success w-100 rounded-pill py-2 fw-bold shadow">
                    Confirm Booking
                </button>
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

    const selectedTrek = ref(null);

    const trekkerStore = useTrekkerStore();

    function selectTrek(trek) {
        selectedTrek.value = trek;
        trek_id.value = trek.trek_id;
        payment_status.value = "";
        toPay.value = true;
    }

    function cancelBooking() {
        toPay.value = false;
        selectedTrek.value = null;
        trek_id.value = null;
    }

    const formatDate = (dateStr) =>
        new Date(dateStr).toLocaleString("en-IN", {
            timeZone: "Asia/Kolkata",
            dateStyle: "medium",
            timeStyle: "short"
    });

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

<style scoped>
.date-card {
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.date-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 0.25rem 0.75rem rgba(25, 135, 84, 0.15) !important;
}

.fade-in {
    animation: fadeIn 0.3s ease-in;
}

.slide-in {
    animation: slideInRight 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes slideInRight {
    from { opacity: 0; transform: translateX(15px); }
    to { opacity: 1; transform: translateX(0); }
}
</style>