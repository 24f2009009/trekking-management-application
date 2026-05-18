<template>
    <div>
        <h2>update staff</h2>
        <form @submit.prevent="updateStaff()">
            <div>
                <label for="old_email">Old Email:</label>
                <input type="email" name="old_email" v-model="form.old_email" required>
            </div>
            <div>
                <label for="name">Name</label>
                <input type="text" name="name" v-model="form.name" >
            </div>
            <div>
                <label for="new_email">Email</label>
                <input type="new_email" name="email" v-model="form.new_email" >
            </div>
            <div>
                <label for="phone">Phone No.</label>
                <input type="text" name="phone" v-model="form.phone" >
            </div>
            <div>
                <label for="password">Password</label>
                <input type="password" name="password" v-model="form.password" >
            </div>
            <button type="submit">+- Update Staff</button>
        </form>
    </div>
</template>


<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';

    const router = useRouter();

    let form = ref({
        name:"",
        old_email:"",
        new_email:"",
        phone:"",
        password:""
    })

    async function updateStaff(){
        try{
            const token = localStorage.getItem("admin_token");
            const res = await axios.patch("http://localhost:5001/api/admin/staff",
                form.value,{
                    headers:{Authorization:`Bearer ${token}`}
                }
            )
            console.log(res.data.message);
            router.replace("/admin");

        }
        catch(error){
            console.log("error occured while updating staff\n",error);
        }
    }
</script>