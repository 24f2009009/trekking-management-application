<template>
    <div>
        <h2>Assign Treks</h2>
        <table>
            <thead>
                <tr>
                    <th>Route Id</th>
                    <th>Name</th>
                    <th>Location</th>
                    <th>Total Hours</th>
                    <th>Total Kms</th>
                    <th>Description</th>
                    <th>Difficulty</th>
                    <th>Typical Staff Required</th>
                    <th>Assigned to</th>
                    <th>Select Staff</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="route in routes" :id="route.route_id">
                    <td>{{route.route_id}}</td>
                    <td>{{route.name}}</td>
                    <td>{{route.location}}</td>
                    <td>{{route.total_hours}}</td>
                    <td>{{route.total_kms}}</td>
                    <td>{{route.description}}</td>
                    <td>{{route.difficulty}}</td>
                    <td>{{route.typical_staff_required}}</td>
                    <td>{{route.assigned_to}}</td>
                    <td><button @click="selectStaff(route.route_id)">Assign</button></td>
                </tr>
            </tbody>
        </table>
        <br>
        <div v-if="showStaffs">
            <AssignStaff @staff-selected="assignStaff" :route_id="form.route_id"></AssignStaff>
        </div>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';
    import { useRouter } from 'vue-router';
    import AssignStaff from './AssignStaff.vue';

    const router = useRouter();
    
    let form = ref({
        staff_id:null,
        route_id:null
    })

    let routes = ref([]);

    let showStaffs = ref(false);

    function selectStaff(id){
        form.value.route_id = id;
        showStaffs.value = true;
    }

    async function assignStaff(id){
        form.value.staff_id = id;
        try{
            const token = localStorage.getItem("admin_token");
            const res = await axios.post("http://localhost:5001/api/admin/assign-treks",form.value,{
                headers:{Authorization:`Bearer ${token}`}
            });
            console.log(res.data.message);
            router.replace("/admin")
        }
        catch(error){

        }
    }
    
    async function fetchRoutes(){
        try{
            const token = localStorage.getItem("admin_token");
            const res = await axios.get("http://localhost:5001/api/admin/trek-routes/active",{
                headers:{Authorization:`Bearer ${token}`}
            });
            routes.value = res.data.data;
            console.log(res.data.message);
        }
        catch(error){
            console.log("error occured while fetching trek routes\n",error);
        }
    }

    onMounted(
        fetchRoutes
    )

</script>