<template>
    <div class="staff-view-wrapper container-fluid px-3 px-md-5 py-5 fade-in">
        
        <!-- Logged In: Show Dashboard -->
        <div v-if="staffStore.isStaffLoggedIn" class="view-transition">
            <StaffDash></StaffDash>
        </div>

        <!-- Logged Out: Show Login Screen (Centered) -->
        <div v-else class="view-transition d-flex justify-content-center align-items-center min-vh-75">
            <div class="w-100" style="max-width: 500px;">
                <StaffLogin></StaffLogin>
            </div>
        </div>

    </div>
</template>

<script setup>
    import { useStaffStore } from "@/stores/staffStore";
    import StaffDash from "@/components/staff/StaffDash.vue";
    import StaffLogin from "@/components/staff/StaffLogin.vue";

    const staffStore = useStaffStore();

</script>

<style scoped>
.staff-view-wrapper {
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