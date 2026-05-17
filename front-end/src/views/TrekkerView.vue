<template>
    <div>
        <h2>trekker page live</h2>
        <div v-if="isLoggedIn">
            <TrekkerDash></TrekkerDash>
        </div>
        <div v-else>
            <TrekkerLoginRegister @logged-in="isLoggedIn=!isLoggedIn"></TrekkerLoginRegister>
        </div>
    </div>
</template>

<script setup>
    import {ref} from "vue";
    import TrekkerDash from "@/components/TrekkerDash.vue";
    import TrekkerLoginRegister from "@/components/TrekkerLoginRegister.vue";

    const isLoggedIn = ref(false);

</script>