<template>
    <div class="row justify-content-center fade-in">
        <div class="col-12 col-xl-10 py-3">
            
            <div class="text-center mb-5">
                <h3 class="text-success fw-bold">
                    Create New Trek Route
                </h3>
                <p class="text-muted small">Design a new adventure by setting the route details, difficulty, and location.</p>
            </div>

            <form @submit.prevent="addTrekRoute()">
                
                <div class="row g-4 mb-4">
                    
                    <div class="col-md-6">
                        <label for="name" class="form-label fw-bold text-dark small">Route Name</label>
                        <input type="text" id="name" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                                   placeholder="e.g. Everest Base Camp" v-model="form.name" required>
                    </div>

                    <div class="col-md-6">
                        <label for="location" class="form-label fw-bold text-dark small">Location</label>
                        <input type="text" id="location" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                                   placeholder="e.g. Nepal, Himalayas" v-model="form.location" required>
                    </div>

                    <div class="col-md-4">
                        <label for="total_hours" class="form-label fw-bold text-dark small">Duration (Hours)</label>
                        <input type="number" id="total_hours" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                                   placeholder="e.g. 72" v-model.number="form.total_hours" min="1" required>
                    </div>

                    <div class="col-md-4">
                        <label for="total_kms" class="form-label fw-bold text-dark small">Distance (KMs)</label>
                        <input type="number" id="total_kms" class="form-control rounded-end-3 bg-light border-0 ps-2" 
                                   placeholder="e.g. 130.5" step="0.1" v-model.number="form.total_kms" min="0.1" required>
                    </div>

                    <div class="col-md-4">
                        <label for="difficulty" class="form-label fw-bold text-dark small">Difficulty Level</label>
                        <select id="difficulty" class="form-select form-select-lg rounded-3 bg-light border-0 custom-select-focus" 
                                v-model="form.difficulty" required>
                            <option value="" disabled>Select difficulty...</option>
                            <option value="easy">🟢 Easy (Beginner Friendly)</option>
                            <option value="moderate">🟡 Moderate (Some Experience)</option>
                            <option value="hard">🔴 Hard (Advanced Trekkers)</option>
                        </select>
                    </div>

                    <div class="col-12">
                        <label for="description" class="form-label fw-bold text-dark small">Route Description</label>
                        <textarea id="description" class="form-control rounded-3 bg-light border-0 p-3 custom-select-focus" 
                                  rows="4" placeholder="Describe the terrain, highlights, and what trekkers should expect..." 
                                  v-model="form.description"></textarea>
                    </div>

                </div>

                <button type="submit" class="btn btn-success w-100 rounded-pill py-3 fw-bold shadow-sm d-flex justify-content-center align-items-center gap-2 mt-2">
                    <span>Publish Trek Route</span>
                </button>

            </form>
        </div>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import { useAdminStore } from '@/stores/adminStore';

    const router = useRouter();

    let form = ref({
        name:"",
        location:"",
        total_hours:null,
        total_kms:null,
        description:"",
        difficulty:""
    })

    const adminStore = useAdminStore();

    async function addTrekRoute(){
        try{
            const token = adminStore.token;
            const res = await axios.post("http://localhost:5001/api/admin/trek-routes",
                form.value,
                {headers:{
                    Authorization:`Bearer ${token}`
                }}
            )
            console.log(res.data.message);
            router.replace("/admin");
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            adminStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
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

.custom-select-focus:focus {
    background-color: #fff !important;
    border: 2px solid #198754 !important;
    box-shadow: 0 0 0 0.25rem rgba(25, 135, 84, 0.25);
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>