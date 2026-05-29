<template>
    <div>
        <h2>staff page live</h2>
        <div v-if="staffStore.isStaffLoggedIn">
            <StaffDash></StaffDash>
        </div>
        <div v-else>
            <StaffLogin></StaffLogin>
        </div>
    </div>
</template>

<script setup>
    import { useStaffStore } from "@/stores/staffStore";
    import StaffDash from "@/components/staff/StaffDash.vue";
    import StaffLogin from "@/components/staff/StaffLogin.vue";

    const staffStore = useStaffStore();

</script>