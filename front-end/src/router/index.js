import { createRouter, createWebHistory } from 'vue-router'
import AdminView from '@/views/AdminView.vue'
import StaffView from '@/views/StaffView.vue'
import TrekkerView from '@/views/TrekkerView.vue'
import LandingView from '@/views/LandingView.vue'
import AddStaff from '@/components/admin/AddStaff.vue'
import UpdateStaff from '@/components/admin/UpdateStaff.vue'
import AddTrekRoute from '@/components/admin/AddTrekRoute.vue'
import UpdateTrekRoute from '@/components/admin/UpdateTrekRoute.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path:"/",component:LandingView},
    {path:"/admin",component:AdminView, children:[
      {path:"add-staff",component:AddStaff},
      {path:"update-staff",component:UpdateStaff},
      {path:"add-trek-route",component:AddTrekRoute},
      {path:"update-trek-route",component:UpdateTrekRoute},
    ]},
    {path:"/staff",component:StaffView},
    {path:"/trekker",component:TrekkerView}
  ],
})

export default router
