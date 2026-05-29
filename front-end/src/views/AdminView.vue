<template>
    <div>
        <h2>admin page live</h2>
        <div v-if="adminStore.isAdminLoggedIn">
            <AdminDash></AdminDash>
        </div>
        <div v-else>
            <AdminLogin></AdminLogin>
        </div>
    </div>
</template>

<script setup>
    import { useAdminStore } from "@/stores/adminStore";
    import AdminDash from "@/components/admin/AdminDash.vue";
    import AdminLogin from '@/components/admin/AdminLogin.vue';

    const adminStore = useAdminStore();

</script>