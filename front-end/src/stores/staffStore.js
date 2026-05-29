import { defineStore } from "pinia";
import { ref } from "vue";

export const useStaffStore = defineStore("staffAuth", () => {

    const token = ref(localStorage.getItem("staff_token") || null);
    const isStaffLoggedIn = ref(localStorage.getItem("isStaffLoggedIn") === "true");

    function login(userToken){
        token.value = userToken;
        isStaffLoggedIn.value = true;

        localStorage.setItem("staff_token",userToken);
        localStorage.setItem("isStaffLoggedIn","true");
    };

    function logout(){
        token.value = null;
        isStaffLoggedIn.value = false;

        localStorage.setItem("staff_token",null);
        localStorage.setItem("isStaffLoggedIn","false");
    };

    function handleAuthError(errorMessage){
        const expiredSignal = ["token has expired"];

        const shouldLogout = expiredSignal.some(msg => 
            errorMessage?.toLowerCase().includes(msg)
        );

        if(shouldLogout){
            console.log("token expired login again !!");
            logout();
        }
    }

    return {
        token,
        isStaffLoggedIn,
        login,
        logout,
        handleAuthError
    }
})