<template>
    <div>
        <nav class="navbar navbar-expand-lg bg-white border-0 rounded-4 green-shadow px-4 py-3 mb-5">
            <div class="container-fluid p-0">
                
                <span class="navbar-brand mb-0 h1 fw-bold text-success">Trekker Portal</span>

                <div class="d-flex align-items-center ms-auto">
                    
                    <div class="dropdown me-4">
                        <button class="btn btn-outline-success dropdown-toggle rounded-pill px-3" type="button" @click="toggleDropdown">
                            Switch View
                        </button>

                        <ul class="dropdown-menu dropdown-menu-end shadow-sm border-0 green-shadow mt-2" :class="{ show: isDropdownOpen }">
                            <li><router-link to="/admin" class="dropdown-item">Admin</router-link></li>
                            <li><router-link to="/staff" class="dropdown-item">Staff</router-link></li>
                            <li><span class="dropdown-item active bg-success border-0">Trekker</span></li>
                        </ul>
                    </div>

                    <span class="me-4 fw-medium text-muted">
                        Hello, {{ trekkerStore.userName || 'Explorer' }}
                    </span>
                    
                    <button class="btn btn-outline-danger rounded-pill px-4 fw-bold" @click="trekkerStore.logout()">Logout</button>
                </div>
            </div>
        </nav>

        <ul class="nav nav-tabs custom-tabs mb-4">
            <li class="nav-item">
                <router-link to="/trekker/browse-routes" class="nav-link" active-class="active">
                    Browse Routes
                </router-link>
            </li>
            <li class="nav-item">
                <router-link to="/trekker/update" class="nav-link" active-class="active">
                    Update Details
                </router-link>
            </li>
             <li class="nav-item">
                <router-link to="/trekker/bookings" class="nav-link" active-class="active">
                    My Bookings
                </router-link>
            </li>
        </ul>

        <div class="dashboard-content">
            <router-view></router-view>
        </div>
    </div>
</template>


<script setup>
    import { useTrekkerStore } from '@/stores/trekkerStore';
    import axios from 'axios';
    import { onMounted } from 'vue';
    import { ref } from 'vue';

    const trekkerStore = useTrekkerStore();

    const isDropdownOpen = ref(false);

    function toggleDropdown() {
        isDropdownOpen.value = !isDropdownOpen.value;
    }

    async function fetchData(){
        try{
            const token = trekkerStore.token;
            const res = await axios.get("http://localhost:5001/api/trekker",{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.msg);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";

            trekkerStore.handleAuthError(errorMessage);

            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchData,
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
</style>