<template>
    <div class="fade-in">
        
        <p class="text-muted small mb-4">
            Setting schedule for Route ID: <span class="fw-bold text-dark">#{{ route_id }}</span>
        </p>

        <form @submit.prevent="createTrek()">
            
            <div class="mb-4">
                <label for="start_date" class="form-label fw-bold text-dark small">Departure Date & Time</label>
                <input type="datetime-local" id="start_date" 
                       class="form-control form-control-lg rounded-3 bg-light border-0" 
                       v-model="form.start_date" required>
            </div>
            
            <div class="mb-4">
                <label for="max_slots" class="form-label fw-bold text-dark small">Maximum Slots Available</label>
                <div class="input-group input-group-lg shadow-none">
                    <span class="input-group-text bg-light border-0 text-muted ps-3 pe-2">👥</span>
                    <input type="number" id="max_slots" 
                           class="form-control rounded-end-3 bg-light border-0 ps-2" 
                           placeholder="e.g. 15" v-model.number="form.max_slots" min="1" required>
                </div>
            </div>
            
            <div class="mb-5">
                <label for="total_cost" class="form-label fw-bold text-dark small">Total Cost (Per Trekker)</label>
                <div class="input-group input-group-lg shadow-none">
                    <span class="input-group-text bg-light border-0 text-success fw-bold ps-4 pe-2">₹</span>
                    <input type="number" id="total_cost" 
                           class="form-control rounded-end-3 bg-light border-0 ps-1" 
                           placeholder="0.00" v-model.number="form.total_cost" min="0" required>
                </div>
            </div>
            
            <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2">
                <span>Send for Approval</span>
            </button>

        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import { useStaffStore } from '@/stores/staffStore';

    const props = defineProps({
        route_id:Number
    })

    const emit = defineEmits(['trek-planned']);

    const router = useRouter();

    let form = ref({
        start_date:"",
        max_slots:null,
        total_cost:null
    })

    const staffStore = useStaffStore();

    async function createTrek(){
        try{
            const payload = {
                route_id:props.route_id,
                start_date:new Date(form.value.start_date).toISOString(),
                max_slots:form.value.max_slots,
                total_cost:form.value.total_cost
            };
            const token = staffStore.token;
            const res = await axios.post("http://localhost:5001/api/staff/treks",payload,{
                headers:{Authorization:`Bearer ${token}`}
            })
            console.log(res.data.msg);
            emit('trek-planned');

            form.value.start_date = "";
            form.value.max_slots = null;
            form.value.total_cost = null;
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }
</script>

<style scoped>
.form-control:focus {
    background-color: #fff !important;
    border: 2px solid #198754 !important;
    box-shadow: 0 0 0 0.25rem rgba(25, 135, 84, 0.25);
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>