<template>
    <div v-if="isInstallable" class="fade-in">
        <button @click="installApp" 
                class="btn btn-dark rounded-pill fw-bold px-4 py-2 shadow d-flex align-items-center gap-2 transition-btn">
                ↓ Install App
        </button>
    </div>
</template>

<script setup>
    import { ref, onMounted, onUnmounted } from 'vue';

    const deferredPrompt = ref(null);
    
    const isInstallable = ref(false);

    const catchInstallPrompt = (e) => {
        e.preventDefault();
        
        deferredPrompt.value = e;
        
        isInstallable.value = true;
    };

    const handleAppInstalled = () => {
        deferredPrompt.value = null;
        isInstallable.value = false;
        console.log('PWA was successfully installed');
    };

    const installApp = async () => {
        if (!deferredPrompt.value) return;

        deferredPrompt.value.prompt();

        const { outcome } = await deferredPrompt.value.userChoice;
        
        console.log(`User response to the install prompt: ${outcome}`);

        deferredPrompt.value = null;
        isInstallable.value = false;
    };

    onMounted(() => {
        window.addEventListener('beforeinstallprompt', catchInstallPrompt);
        window.addEventListener('appinstalled', handleAppInstalled);
    });

    onUnmounted(() => {
        window.removeEventListener('beforeinstallprompt', catchInstallPrompt);
        window.removeEventListener('appinstalled', handleAppInstalled);
    });
</script>

<style scoped>
.transition-btn {
    transition: all 0.2s ease-in-out;
}

.transition-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15) !important;
}

.fade-in {
    animation: fadeIn 0.5s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>