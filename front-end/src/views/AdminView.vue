<template>
    <div class="admin-view-wrapper container-fluid px-3 px-md-5 py-4 fade-in">
        
        <div v-if="adminStore.isAdminLoggedIn" class="view-transition">
            <AdminDash></AdminDash>
        </div>

        <div v-else class="view-transition d-flex justify-content-center align-items-center min-vh-75">
            <div class="w-100" style="max-width: 500px;">
                <AdminLogin></AdminLogin>
            </div>
        </div>

    </div>
</template>

<script setup>
    import { useAdminStore } from "@/stores/adminStore";
    import AdminDash from "@/components/admin/AdminDash.vue";
    import AdminLogin from '@/components/admin/AdminLogin.vue';

    const adminStore = useAdminStore();

</script>

<style scoped>
.admin-view-wrapper {
    min-height: 80vh; 
}

.min-vh-75 {
    min-height: 75vh;
}

.fade-in {
    animation: fadeIn 0.5s ease-in-out;
}

.view-transition {
    animation: slideUp 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes slideUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>