import { ref } from "vue";
import { defineStore } from "pinia";


export const useTrekkerStore = defineStore("trekker_auth",() => {

    const token = ref(localStorage.getItem("trekker_token") || null);
    const isTrekkerLoggedIn = ref(localStorage.getItem("isTrekkerLoggedIn") === "true");

    function login(userToken){
        token.value = userToken;
        isTrekkerLoggedIn.value = true;

        localStorage.setItem("trekker_token",userToken);
        localStorage.setItem("isTrekkerLoggedIn","true");
    };

    function logout(){
        token.value = null;
        isTrekkerLoggedIn.value = false;

        localStorage.setItem("trekker_token",null);
        localStorage.setItem("isTrekkerLoggedIn","false");
    };

    function handleAuthError(errorMessage){
        const expiredSignal = ["token has expired"];

        const shouldLogout = expiredSignal.some(msg => 
            errorMessage?.toLowerCase().includes(msg)
        );

        if (shouldLogout){
            console.log("token has expired login again");
            logout();
        }
    }

    return{
        token,
        isTrekkerLoggedIn,
        login,
        logout,
        handleAuthError
    }
})
