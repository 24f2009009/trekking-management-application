import { createRouter, createWebHistory } from 'vue-router'
import AdminView from '@/views/AdminView.vue'
import StaffView from '@/views/StaffView.vue'
import TrekkerView from '@/views/TrekkerView.vue'
import LandingView from '@/views/LandingView.vue'
import AddStaff from '@/components/admin/AddStaff.vue'
import UpdateStaff from '@/components/admin/UpdateStaff.vue'
import AddTrekRoute from '@/components/admin/AddTrekRoute.vue'
import UpdateTrekRoute from '@/components/admin/UpdateTrekRoute.vue'
import UpdateTrekker from '@/components/trekker/UpdateTrekker.vue'
import AssignTrekRoutes from '@/components/admin/AssignTrekRoutes.vue'
import AssignedTrekRoutes from '@/components/staff/AssignedTrekRoutes.vue'
import TreksNeedApproval from '@/components/admin/TreksNeedApproval.vue'
import TrekStatusUpdate from '@/components/staff/TrekStatusUpdate.vue'
import AvailableRoutes from '@/components/trekker/AvailableRoutes.vue'
import ManageTrekkers from '@/components/admin/ManageTrekkers.vue'
import ManageAllTreks from '@/components/admin/ManageAllTreks.vue'
import TrekkerBookings from '@/components/trekker/TrekkerBookings.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path:"/",component:LandingView},
    {path:"/admin",component:AdminView, children:[
      {path:"add-staff",component:AddStaff},
      {path:"update-staff",component:UpdateStaff},
      {path:"add-trek-route",component:AddTrekRoute},
      {path:"update-trek-route",component:UpdateTrekRoute},
      {path:"assign-treks",component:AssignTrekRoutes},
      {path:"approve-treks",component:TreksNeedApproval},
      {path:"manage-trekkers",component:ManageTrekkers},
      {path:"manage-treks",component:ManageAllTreks},
    ]},
    {path:"/staff",component:StaffView,children:[
      {path:"assigned-trek-routes",component:AssignedTrekRoutes},
      {path:"update-trek-status",component:TrekStatusUpdate}
    ]},
    {path:"/trekker",component:TrekkerView,children:[
      {path:"update",component:UpdateTrekker},
      {path:"browse-routes",component:AvailableRoutes},
      {path:"bookings",component:TrekkerBookings}
    ]}
  ],
})

export default router
