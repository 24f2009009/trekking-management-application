<template>
    <div>
        <h2>Admin Dash</h2>
        <router-link to="/admin/add-staff">Add Staff</router-link><br>
        <router-link to="/admin/update-staff">Update Staff</router-link><br>
        <router-link to="/admin/add-trek-route">Add Trek Route</router-link><br>
        <router-link to="/admin/update-trek-route">Update Trek Route</router-link><br>
        <router-link to="/admin/assign-treks">Assign Treks</router-link><br>
        <router-link to="/admin/approve-treks">Approve Treks</router-link><br>
        <router-link to="/admin/manage-trekkers">Manage Trekkers</router-link><br>
        <router-link to="/admin/manage-treks">Manage All Treks</router-link>
        <router-view></router-view>
    </div>
</template>