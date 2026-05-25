<template>
    <div>
        <h2>Trekker Dash</h2>
        <router-link to="/trekker/update">Update Details</router-link><br>
        <router-link to="/trekker/browse-routes">Browse Routes</router-link><br>
        <router-link to="/trekker/bookings">Bookings</router-link><br>
        <router-view></router-view>
    </div>
</template>