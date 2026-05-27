<template>
    <div>
        <h2>Staff Members(for route with id={{route_id}})</h2>
        <table>
            <thead>
                <tr>
                    <th>Staff Id</th>
                    <th>Name</th>
                    <th>Email</th>
                    <th>Phone</th>
                    <th>Active Assignments</th>
                    <th>Assign</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="staff in staffs" :id="staff.staff_id">
                    <td>{{staff.staff_id}}</td>
                    <td>{{staff.name}}</td>
                    <td>{{staff.email}}</td>
                    <td>{{staff.phone}}</td>
                    <td>{{staff.active_assignments}}</td>
                    <td><button @click="emit('staff-selected',staff.staff_id)">Assign</button></td>
                </tr>
            </tbody>
        </table>
    </div>
</template>

<script setup>
    import { ref,onMounted } from 'vue';
    import axios from 'axios';

    defineProps({
        route_id: Number
    })

    let staffs = ref([]);

    const emit = defineEmits(["staff-selected"]);

    async function fetchStaffs(){
        try{
            const token = localStorage.getItem("admin_token");
            const res = await axios.get("http://localhost:5001/api/admin/staff/active",{
                headers:{Authorization:`Bearer ${token}`}
            });
            staffs.value = res.data.data;
            console.log(res.data.message);
        }
        catch(error){
            console.log("error occured while fetching staff members\n",error);
        }
    }

    onMounted(
        fetchStaffs
    )
</script>