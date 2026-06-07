<template>
    <div class="fade-in">
        
        <p class="text-muted small mb-4">
            Modifying capacity for Trek ID: <span class="fw-bold text-dark">#{{ props.trek_id }}</span>
        </p>

        <form @submit.prevent="increaseSlots()">
            
            <div class="mb-4">
                <label for="slots" class="form-label fw-bold text-dark small">Additional Slots to Add</label>
                
                <div class="input-group input-group-lg shadow-none">
                    <span class="input-group-text bg-light border-0 text-success ps-3 pe-2">
                        ⊕
                    </span>
                    <input type="number" id="slots" 
                           class="form-control rounded-end-3 bg-light border-0 ps-2" 
                           v-model.number="slots" min="1" placeholder="e.g. 5" required>
                </div>
                
                <div class="form-text mt-2 small text-muted">
                    Enter the number of <strong>new</strong> slots to add to the existing capacity.
                </div>
            </div>
            
            <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2">
                <span>Confirm Increase</span>
            </button>

        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useStaffStore } from '@/stores/staffStore';

    const props = defineProps({
        trek_id: Number,
    });

    const emit = defineEmits(['slots-updated']);

    const slots = ref(null);
    const staffStore = useStaffStore();

    async function increaseSlots(){
        try {
            const token = staffStore.token;
            const res = await axios.patch("http://localhost:5001/api/staff/treks", {
                slots: slots.value, 
                trek_id: props.trek_id
            }, {
                headers: { Authorization: `Bearer ${token}` }
            });
            
            console.log(res.data.msg);
            
            emit('slots-updated');
            
            slots.value = null;
        }
        catch(e) {
            const errorMessage = e.response?.data?.msg || "";
            staffStore.handleAuthError(errorMessage);
            console.log(`${errorMessage}\n`, e);
        }
    }
</script>

<style scoped>
.input-group:focus-within .input-group-text,
.input-group:focus-within .form-control {
    background-color: #fff !important;
    border-top: 2px solid #198754 !important;
    border-bottom: 2px solid #198754 !important;
}

.input-group:focus-within .input-group-text {
    border-left: 2px solid #198754 !important;
}

.input-group:focus-within .form-control {
    border-right: 2px solid #198754 !important;
    box-shadow: none;
}

.fade-in {
    animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>