<template>
    <div class="admin-layout bg-light min-vh-100 fade-in">
        
        <nav class="navbar navbar-expand-lg bg-white border-bottom px-3 py-3 sticky-top z-3">
            <div class="container-fluid">
                
                <button class="btn btn-outline-success d-lg-none me-2" type="button" @click="toggleSidebar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="currentColor" class="bi bi-list" viewBox="0 0 16 16">
                        <path fill-rule="evenodd" d="M2.5 12a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5zm0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5zm0-4a.5.5 0 0 1 .5-.5h10a.5.5 0 0 1 0 1H3a.5.5 0 0 1-.5-.5z"/>
                    </svg>
                </button>

                <span class="navbar-brand mb-0 h1 fw-bold text-success d-flex align-items-center gap-2">
                    Admin Portal
                </span>

                <div class="d-flex align-items-center ms-auto">
                    <div class="dropdown me-3">
                        <button class="btn btn-sm btn-outline-secondary dropdown-toggle rounded-pill px-3" type="button" data-bs-toggle="dropdown" aria-expanded="false">
                            Switch View
                        </button>
                        <ul class="dropdown-menu dropdown-menu-end shadow-sm border-0 mt-2">
                            <li><span class="dropdown-item active bg-success border-0">Admin</span></li>
                            <li><router-link to="/staff" class="dropdown-item">Staff</router-link></li>
                            <li><router-link to="/trekker" class="dropdown-item">Trekker</router-link></li>
                        </ul>
                    </div>
                    
                    <button class="btn btn-sm btn-danger rounded-pill px-3 fw-bold shadow-sm" @click="adminStore.logout()">Logout</button>
                </div>
            </div>
        </nav>

        <div class="d-flex w-100">
            
            <aside class="sidebar bg-white border-end transition-sidebar" :class="{ 'sidebar-open': isSidebarOpen }">
                <div class="p-3">
                    <p class="text-muted small fw-bold text-uppercase mb-3 px-2">Core Actions</p>
                    <ul class="nav flex-column gap-1 mb-4">
                        <li class="nav-item">
                            <router-link to="/admin/add-staff" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">Add Staff</router-link>
                        </li>
                        <li class="nav-item">
                            <router-link to="/admin/add-trek-route" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">Add Route</router-link>
                        </li>
                        <li class="nav-item">
                            <router-link to="/admin/assign-treks" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">Assign Routes</router-link>
                        </li>
                        <li class="nav-item">
                            <router-link to="/admin/approve-treks" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">Approve Treks</router-link>
                        </li>
                        <li class="nav-item">
                            <router-link to="/admin/stats" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">Statistics</router-link>
                        </li>
                    </ul>

                    <p class="text-muted small fw-bold text-uppercase mb-3 px-2">Management</p>
                    <ul class="nav flex-column gap-1">
                        <li class="nav-item">
                            <router-link to="/admin/manage-routes" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">All Routes</router-link>
                        </li>
                        <li class="nav-item">
                            <router-link to="/admin/manage-treks" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">All Treks</router-link>
                        </li>
                        <li class="nav-item">
                            <router-link to="/admin/manage-staffs" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">Staff List</router-link>
                        </li>
                        <li class="nav-item">
                            <router-link to="/admin/manage-trekkers" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">Trekkers</router-link>
                        </li>
                        <li class="nav-item">
                            <router-link to="/admin/trek-history" class="nav-link rounded-3 text-dark custom-nav-link" active-class="active-nav">History</router-link>
                        </li>
                    </ul>
                </div>
            </aside>

            <div v-if="isSidebarOpen" class="sidebar-overlay d-lg-none" @click="toggleSidebar"></div>

            <main class="main-content flex-grow-1 p-3 p-md-4 transition-main">
                
                <div class="row g-3 mb-4" v-if="data.total_treks !== undefined">
                    
                    <div class="col-6 col-xl-3">
                        <div class="card border-0 bg-primary bg-opacity-10 rounded-4 h-100 p-3 shadow-sm">
                            <div class="text-primary small fw-bold mb-1">TOTAL TREKS</div>
                            <div class="fs-2 fw-bold text-dark">{{ data.total_treks }}</div>
                        </div>
                    </div>
                    
                    <div class="col-6 col-xl-3">
                        <div class="card border-0 bg-success bg-opacity-10 rounded-4 h-100 p-3 shadow-sm">
                            <div class="text-success small fw-bold mb-1">TOTAL BOOKINGS</div>
                            <div class="fs-2 fw-bold text-dark">{{ data.total_bookings }}</div>
                        </div>
                    </div>
                    
                    <div class="col-6 col-xl-3">
                        <div class="card border-0 bg-warning bg-opacity-10 rounded-4 h-100 p-3 shadow-sm">
                            <div class="text-warning small fw-bold mb-1" style="filter: brightness(0.8);">TOTAL STAFF</div>
                            <div class="fs-2 fw-bold text-dark">{{ data.total_staff }}</div>
                        </div>
                    </div>
                    
                    <div class="col-6 col-xl-3">
                        <div class="card border-0 bg-info bg-opacity-10 rounded-4 h-100 p-3 shadow-sm">
                            <div class="text-info small fw-bold mb-1" style="filter: brightness(0.8);">TOTAL TREKKERS</div>
                            <div class="fs-2 fw-bold text-dark">{{ data.total_trekkers }}</div>
                        </div>
                    </div>

                </div>

                <div class="content-wrapper rounded-4 bg-white p-4 shadow-sm border">
                    <router-view></router-view>
                </div>

            </main>
        </div>
    </div>
</template>


<script setup>
    import axios from 'axios';
    import { ref,onMounted } from 'vue';
    import { useAdminStore } from '@/stores/adminStore';

    const adminStore = useAdminStore();

    const data = ref({});
    const isSidebarOpen = ref(false);

    function toggleSidebar() {
        isSidebarOpen.value = !isSidebarOpen.value;
    }

    async function fetchData(){
        try{
            const token = adminStore.token;
            const res = await axios.get("http://localhost:5001/api/admin",{
                headers:{Authorization:`Bearer ${token}`}
            });
            data.value = res.data.data;
            console.log(res.data.message);
        }
        catch(e){
            const errorMessage = e.response?.data?.msg || "";
            
            adminStore.handleAuthError(errorMessage);
            
            console.log(`${errorMessage}\n`,e);
        }
    }

    onMounted(
        fetchData,
    )
</script>

<style scoped>
.admin-layout {
    overflow-x: hidden;
}

.sidebar {
    width: 250px;
    height: calc(100vh - 73px); 
    position: sticky;
    top: 73px;
    overflow-y: auto;
    z-index: 1000;
}

.main-content {
    min-height: calc(100vh - 73px);
}


.custom-nav-link {
    padding: 0.6rem 1rem;
    font-weight: 500;
    transition: all 0.2s ease;
}

.custom-nav-link:hover {
    background-color: rgba(25, 135, 84, 0.05); /* Very light green */
    color: #198754 !important;
}

.active-nav {
    background-color: rgba(25, 135, 84, 0.1) !important;
    color: #198754 !important;
    font-weight: 700;
}


@media (max-width: 991.98px) {
    .sidebar {
        position: fixed;
        left: -250px; 
        height: 100vh;
        top: 0;
        z-index: 1045; 
    }
    
    .sidebar-open {
        left: 0;
    }
    
    .sidebar-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        background-color: rgba(0, 0, 0, 0.5);
        z-index: 1040;
    }
}

.transition-sidebar {
    transition: left 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}

.fade-in {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
</style>