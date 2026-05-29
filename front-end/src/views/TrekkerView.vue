<template>
    <div>
        <h2>trekker page live</h2>
        <div v-if="trekkerStore.isTrekkerLoggedIn">
            <TrekkerDash></TrekkerDash>
        </div>
        <div v-else>
            <TrekkerLoginRegister></TrekkerLoginRegister>
        </div>
    </div>
</template>

<script setup>
    import { useTrekkerStore } from "@/stores/trekkerStore";
    import TrekkerDash from "@/components/trekker/TrekkerDash.vue";
    import TrekkerLoginRegister from "@/components/trekker/TrekkerLoginRegister.vue";

    const trekkerStore = useTrekkerStore();

</script>