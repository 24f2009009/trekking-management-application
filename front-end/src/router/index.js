import { createRouter, createWebHistory } from 'vue-router'
import AdminView from '@/views/AdminView.vue'
import StaffView from '@/views/StaffView.vue'
import TrekkerView from '@/views/TrekkerView.vue'
import LandingView from '@/views/LandingView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path:"/",component:LandingView},
    {path:"/admin",component:AdminView},
    {path:"/staff",component:StaffView},
    {path:"/trekker",component:TrekkerView}
  ],
})

export default router
