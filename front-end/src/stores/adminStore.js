import { defineStore } from "pinia";
import { ref } from "vue";

export const useAdminStore = defineStore('adminAuth', () => {
    
    
    const token = ref(localStorage.getItem("admin_token") || null);
    const isAdminLoggedIn = ref(localStorage.getItem("isAdminLoggedIn") === "true");

    function login(userToken){
        token.value = userToken;
        isAdminLoggedIn.value = true;

        localStorage.setItem("admin_token",userToken);
        localStorage.setItem("isAdminLoggedIn","true");
    };

    function logout(){
        token.value = null;
        isAdminLoggedIn.value = false;

        localStorage.setItem("admin_token",null);
        localStorage.setItem("isAdminLoggedIn","false");

    };

  function handleAuthError(errorMessage){
        const expiredSignal = ["token has expired"];

        const shouldLogout = expiredSignal.some(msg => 
            errorMessage?.toLowerCase().includes(msg)
        );

        if (shouldLogout){
            console.log("token expired login again !!");
            logout();
        }
    }

    return{
        token,
        isAdminLoggedIn,
        login,
        logout,
        handleAuthError
    }

})