<template>
    <div>
        <h2>staff page live</h2>
        <div v-if="isLoggedIn">
            <StaffDash></StaffDash>
        </div>
        <div v-else>
            <StaffLogin @logged-in="isLoggedIn=!isLoggedIn"></StaffLogin>
        </div>
    </div>
</template>

<script setup>
    import {ref} from "vue";
    import StaffDash from "@/components/staff/StaffDash.vue";
    import StaffLogin from "@/components/staff/StaffLogin.vue";


    const isLoggedIn = ref(false);

</script>