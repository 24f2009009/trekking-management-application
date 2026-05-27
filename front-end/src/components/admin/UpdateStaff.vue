<template>
    <div>
        <h2>update staff(staff id = {{sendForm.staff_id}})</h2>
        <form @submit.prevent="updateStaff()">
            <div>
                <label for="name">Name</label>
                <input type="text" name="name" v-model="sendForm.name" >
            </div>
            <div>
                <label for="email">Email</label>
                <input type="email" name="email" v-model="sendForm.email" >
            </div>
            <div>
                <label for="phone">Phone No.</label>
                <input type="text" name="phone" v-model="sendForm.phone" >
            </div>
            <div>
                <label for="password">Password</label>
                <input type="password" name="password" v-model="sendForm.password" >
            </div>
            <div>
                <select name="status" v-model="sendForm.status">
                    <option value="active">Active</option>
                    <option value="inactive">Inactive</option>
                    <option value="blacklisted">Blacklist</option>
                </select>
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

    const props = defineProps({
        form:Object,
    })
    
    let sendForm = ref({
        staff_id:props.form.staff_id,
        name:props.form.name,
        email:props.form.email,
        phone:props.form.phone,
        password:"",
        status:props.form.status
    })

    async function updateStaff(){
        try{
            const token = localStorage.getItem("admin_token");
            const res = await axios.patch("http://localhost:5001/api/admin/staff",
                sendForm.value,{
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