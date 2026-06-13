<template>
    <div class="landing-wrapper d-flex align-items-center justify-content-center min-vh-100 py-5 px-3 fade-in">
        <div class="container text-center" style="max-width: 1100px;">
            
            <div class="mb-5">
                <div class="hero-icon mb-3">🏔️</div>
                <h1 class="display-4 fw-bolder text-dark mb-3 tracking-tight">
                    Welcome to <span class="text-success">Trekker</span>
                </h1>
                <p class="lead text-muted mx-auto" style="max-width: 600px;">
                    Your complete wilderness adventure management platform. Select your destination below to securely access your portal.
                </p>
            </div>

            <div class="d-flex justify-content-center mb-5">
                <InstallButton></InstallButton>
            </div>

            <div class="row g-4 justify-content-center align-items-stretch">
                
                <div class="col-12 col-md-4">
                    <router-link to="/trekker" class="text-decoration-none h-100 d-block">
                        <div class="card h-100 border-0 rounded-4 p-4 p-xl-5 portal-card">
                            <div class="card-body p-0 d-flex flex-column align-items-center justify-content-center">
                                <div class="display-3 mb-3 icon-lift">🎒</div>
                                <h3 class="fw-bold text-dark mb-2">Explorer</h3>
                                <p class="text-muted small mb-0">
                                    Discover routes, book your next adventure, and manage your upcoming treks.
                                </p>
                            </div>
                        </div>
                    </router-link>
                </div>

                <div class="col-12 col-md-4">
                    <router-link to="/staff" class="text-decoration-none h-100 d-block">
                        <div class="card h-100 border-0 rounded-4 p-4 p-xl-5 portal-card">
                            <div class="card-body p-0 d-flex flex-column align-items-center justify-content-center">
                                <div class="display-3 mb-3 icon-lift">🧑‍💼</div>
                                <h3 class="fw-bold text-dark mb-2">Staff</h3>
                                <p class="text-muted small mb-0">
                                    Plan schedules, review trekker rosters, and manage your assigned routes.
                                </p>
                            </div>
                        </div>
                    </router-link>
                </div>

                <div class="col-12 col-md-4">
                    <router-link to="/admin" class="text-decoration-none h-100 d-block">
                        <div class="card h-100 border-0 rounded-4 p-4 p-xl-5 portal-card">
                            <div class="card-body p-0 d-flex flex-column align-items-center justify-content-center">
                                <div class="display-3 mb-3 icon-lift">👑</div>
                                <h3 class="fw-bold text-dark mb-2">Admin</h3>
                                <p class="text-muted small mb-0">
                                    System command center. Oversee personnel, approve treks, and manage the database.
                                </p>
                            </div>
                        </div>
                    </router-link>
                </div>

            </div>
            
            <div class="mt-5 pt-4 text-muted small">
                &copy; {{ new Date().getFullYear() }} Trekker Management System. All rights reserved.
            </div>

        </div>
    </div>
</template>

<script setup>
import InstallButton from '@/components/InstallButton.vue';
</script>

<style scoped>
.landing-wrapper {
    background: radial-gradient(circle at top, #f0fdf4 0%, #f8f9fa 100%);
    overflow-x: hidden;
}

.hero-icon {
    font-size: 5rem;
    line-height: 1;
    filter: drop-shadow(0 10px 15px rgba(25, 135, 84, 0.2));
    animation: float 6s ease-in-out infinite;
}

.tracking-tight {
    letter-spacing: -0.05em;
}

.portal-card {
    background-color: #ffffff;
    box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.05);
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    cursor: pointer;
}

.portal-card:hover {
    transform: translateY(-10px);
    box-shadow: 0 1.5rem 2.5rem rgba(25, 135, 84, 0.15) !important;
}

.icon-lift {
    transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.portal-card:hover .icon-lift {
    transform: scale(1.15) translateY(-5px);
}

.fade-in {
    animation: fadeIn 0.6s ease-out forwards;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-15px); }
    100% { transform: translateY(0px); }
}
</style>