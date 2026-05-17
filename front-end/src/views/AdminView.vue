<template>
    <div>
        <h2>admin page live</h2>
        <div v-if="isLoggedIn">
            <AdminDash></AdminDash>
        </div>
        <div v-else>
            <AdminLogin @logged-in="isLoggedIn=!isLoggedIn"></AdminLogin>
        </div>
    </div>
</template>

<script setup>
    import {ref} from "vue";
    import AdminDash from '@/components/AdminDash.vue';
    import AdminLogin from '@/components/AdminLogin.vue';

    const isLoggedIn = ref(false);

</script>