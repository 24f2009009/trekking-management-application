<template>
    <div>
        <h2>Update Trek Route</h2>
        <form @submit.prevent="updateTrekRoute()">
            <div>
                <label for="old_name">Old Name</label>
                <input type="text" name="old_name" v-model="form.old_name" required>
            </div>
            <div>
                <label for="new_name">Name</label>
                <input type="text" name="new_name" v-model="form.new_name" >
            </div>
            <div>
                <label for="location">Location</label>
                <input type="text" name="location" v-model="form.location" >
            </div>
            <div>
                <label for="total_hours">Total Hours</label>
                <input type="number" name="total_hours" v-model.number="form.total_hours" >
            </div>
            <div>
                <label for="total_kms">Total Kms</label>
                <input type="number" step="0.1" v-model.number="form.total_kms" >
            </div>
            <div>
                <label for="description">Description</label>
                <textarea name="description" v-model="form.description"></textarea>
            </div>
            <div>
                <label for="difficulty">Difficulty</label>
                <select name="difficulty" v-model="form.difficulty" >
                    <option value="easy">Easy</option>
                    <option value="moderate">Moderate</option>
                    <option value="hard">Hard</option>
                </select>
            </div>
            <div>
                <label for="status">Status</label>
                <select name="status" v-model="form.status" >
                    <option value="active">Active</option>
                    <option value="inactive">Inactive</option>
                </select>
            </div>
            <button type="submit">+Update Trek Route</button>
        </form>
    </div>
</template>

<script setup>
    import { ref } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';

    const router = useRouter();

    let form = ref({
        old_name:"",
        new_name:"",
        location:"",
        total_hours:null,
        total_kms:null,
        description:"",
        difficulty:"",
        status:""
    })

async function updateTrekRoute(){
    try{
        const token = localStorage.getItem("admin_token");
        const res = await axios.patch("http://localhost:5001/api/admin/trek-routes",
            form.value,
            {headers:{
                Authorization:`Bearer ${token}`
            }}
        )
        console.log(res.data.message);
        router.replace("/admin");
    }
    catch(error){
        console.log("error occured while updating a trek route\n",error);
    }
}

</script>