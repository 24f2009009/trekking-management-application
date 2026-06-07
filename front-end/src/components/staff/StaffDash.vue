<template>
    <div class="fade-in">
        <nav class="navbar navbar-expand-lg bg-white border-0 rounded-4 green-shadow px-4 py-3 mb-4 position-relative z-3">
            <div class="container-fluid p-0">
                
                <span class="navbar-brand mb-0 h1 fw-bold text-success">Staff Portal</span>

                <div class="d-flex align-items-center ms-auto">
                    
                    <div class="dropdown me-4">
                        <button class="btn btn-outline-success dropdown-toggle rounded-pill px-3" type="button" @click="toggleDropdown">
                            Switch View
                        </button>

                        <ul class="dropdown-menu dropdown-menu-end shadow-sm border-0 green-shadow mt-2" :class="{ show: isDropdownOpen }">
                            <li><router-link to="/admin" class="dropdown-item">Admin</router-link></li>
                            <li><span class="dropdown-item active bg-success border-0">Staff</span></li>
                            <li><router-link to="/trekker" class="dropdown-item">Trekker</router-link></li>
                        </ul>
                    </div>

                    <span class="me-4 fw-medium text-muted d-none d-md-inline">
                        Hello, Staff Member
                    </span>
                    
                    <button class="btn btn-outline-danger rounded-pill px-4 fw-bold" @click="staffStore.logout()">Logout</button>
                </div>
            </div>
        </nav>

        <div class="row mb-4" v-if="home_data.total_registered_users !== undefined">
            <div class="col-12">
                <div class="card border-0 bg-success-subtle rounded-4 px-4 py-3 d-flex flex-row align-items-center justify-content-between shadow-sm">
                    <div class="d-flex align-items-center gap-2">
                        <span class="fs-4">📊</span>
                        <span class="text-success fw-bold">Platform Overview</span>
                    </div>
                    <span class="badge bg-success rounded-pill px-3 py-2 fs-6">
                        Total Registered Users: {{ home_data.total_registered_users }}
                    </span>
                </div>
            </div>
        </div>

        <ul class="nav nav-tabs custom-tabs mb-4">
            <li class="nav-item">
                <router-link to="/staff/assigned-trek-routes" class="nav-link" active-class="active">
                    Assigned Routes
                </router-link>
            </li>
            <li class="nav-item">
                <router-link to="/staff/update-trek-status" class="nav-link" active-class="active">
                    Update Trek Status
                </router-link>
            </li>
        </ul>

        <div class="dashboard-content transition-col">
            <router-view></router-view>
        </div>
    </div>
</template>

<script setup>
    import { onMounted,ref } from 'vue';
    import axios from 'axios';
    import { useStaffStore } from '@/stores/staffStore';

    const staffStore = useStaffStore();
    
    const home_data = ref({});
    const isDropdownOpen = ref(false);

    function toggleDropdown() {
        isDropdownOpen.value = !isDropdownOpen.value;
    }

    async function fetchHomeData(){
        try{
            const token = staffStore.token;
            const res = await axios.get("http://localhost:5001/api/staff",{
                headers:{Authorization:`Bearer ${token}`}
            });
            home_data.value = res.data.data
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            staffStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchHomeData,
    )
</script>

<style scoped>
.green-shadow {
    box-shadow: 0 0.5rem 1rem rgba(25, 135, 84, 0.15) !important;
    transition: box-shadow 0.3s ease-in-out, transform 0.3s ease-in-out;
}

.green-shadow:hover {
    box-shadow: 0 1rem 2rem rgba(25, 135, 84, 0.2) !important;
    transform: translateY(-3px);
}

.custom-tabs {
    border-bottom: 2px solid #e9ecef; 
}

.custom-tabs .nav-link {
    border: none;
    color: #6c757d; 
    font-weight: 500;
    padding: 0.75rem 1.5rem;
    margin-bottom: -2px; 
    transition: color 0.3s ease;
}

.custom-tabs .nav-link:hover {
    color: #198754; 
    background-color: transparent;
    border: none;
}

.custom-tabs .nav-link.active {
    color: #198754 !important; 
    background-color: transparent;
    border: none;
    border-bottom: 3px solid #198754;
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>