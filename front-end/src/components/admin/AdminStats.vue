<template>
  <div class="container py-4">
    <h2 class="mb-4 text-dark fw-bold">Admin Analytics Dashboard</h2>

    <div v-if="isLoading" class="alert alert-info text-center py-5 shadow-sm" role="alert">
      <div class="spinner-border text-info mb-2" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
      <p class="mb-0 fs-5">Loading statistics...</p>
    </div>

    <div v-else-if="errorMessage" class="alert alert-danger text-center shadow-sm" role="alert">
      <h4 class="alert-heading">Oops!</h4>
      <p class="mb-0">{{ errorMessage }}</p>
    </div>

    <div v-else>
      
      <div class="row mb-4 g-3">
        <div class="col-xl-3 col-sm-6">
          <div class="card h-100 shadow-sm border-0">
            <div class="card-body text-center">
              <h6 class="text-muted text-uppercase fw-semibold mb-2">Total Revenue</h6>
              <h3 class="display-6 fw-bold text-dark mb-0">₹{{ kpis.total_revenue?.toFixed(2) }}</h3>
            </div>
          </div>
        </div>

        <div class="col-xl-3 col-sm-6">
          <div class="card h-100 shadow-sm border-0">
            <div class="card-body text-center">
              <h6 class="text-muted text-uppercase fw-semibold mb-2">Active Treks</h6>
              <h3 class="display-6 fw-bold text-dark mb-0">{{ kpis.active_treks }}</h3>
            </div>
          </div>
        </div>

        <div class="col-xl-3 col-sm-6">
          <div class="card h-100 shadow-sm border-0">
            <div class="card-body text-center">
              <h6 class="text-muted text-uppercase fw-semibold mb-2">Total Users</h6>
              <h3 class="display-6 fw-bold text-dark mb-0">{{ kpis.total_users }}</h3>
            </div>
          </div>
        </div>

        <div class="col-xl-3 col-sm-6">
          <div class="card h-100 shadow-sm border-0 border-bottom border-warning border-4">
            <div class="card-body text-center">
              <h6 class="text-muted text-uppercase fw-semibold mb-2">Pending Actions</h6>
              <h3 class="display-6 fw-bold text-warning mb-0">{{ kpis.pending_actions }}</h3>
            </div>
          </div>
        </div>
      </div>

      <div class="row g-4">
        <div class="col-lg-6">
          <div class="card shadow-sm border-0 h-100">
            <div class="card-body">
              <h5 class="card-title text-secondary mb-3">Bookings Over Time</h5>
              <div class="canvas-container">
                <Line v-if="bookingsChartData" :data="bookingsChartData" :options="chartOptions" />
              </div>
            </div>
          </div>
        </div>

        <div class="col-lg-6">
          <div class="card shadow-sm border-0 h-100">
            <div class="card-body">
              <h5 class="card-title text-secondary mb-3">Most Popular Routes</h5>
              <div class="canvas-container">
                <Bar v-if="popularRoutesChartData" :data="popularRoutesChartData" :options="chartOptions" />
              </div>
            </div>
          </div>
        </div>

        <div class="col-lg-4 col-md-6">
          <div class="card shadow-sm border-0 h-100">
            <div class="card-body">
              <h5 class="card-title text-secondary mb-3">Payment Status</h5>
              <div class="canvas-container">
                <Doughnut v-if="paymentStatusChartData" :data="paymentStatusChartData" :options="chartOptions" />
              </div>
            </div>
          </div>
        </div>

        <div class="col-lg-4 col-md-6">
          <div class="card shadow-sm border-0 h-100">
            <div class="card-body">
              <h5 class="card-title text-secondary mb-3">Booking Status</h5>
              <div class="canvas-container">
                <Pie v-if="bookingStatusChartData" :data="bookingStatusChartData" :options="chartOptions" />
              </div>
            </div>
          </div>
        </div>

        <div class="col-lg-4 col-md-12">
          <div class="card shadow-sm border-0 h-100">
            <div class="card-body">
              <h5 class="card-title text-secondary mb-3">User Roles</h5>
              <div class="canvas-container">
                <Doughnut v-if="userBaseChartData" :data="userBaseChartData" :options="chartOptions" />
              </div>
            </div>
          </div>
        </div>

        <div class="col-12">
          <div class="card shadow-sm border-0 h-100">
            <div class="card-body">
              <h5 class="card-title text-secondary mb-3">Staff Workload</h5>
              <div class="canvas-container">
                <Bar v-if="staffWorkloadChartData" :data="staffWorkloadChartData" :options="horizontalBarOptions" />
              </div>
            </div>
          </div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAdminStore } from '@/stores/adminStore'
import axios from 'axios'
import { Line, Bar, Doughnut, Pie } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js'

ChartJS.register(
  CategoryScale, LinearScale, PointElement, LineElement, 
  BarElement, ArcElement, Title, Tooltip, Legend
)

const isLoading = ref(true)
const errorMessage = ref('')
const kpis = ref({})

const bookingsChartData = ref(null)
const popularRoutesChartData = ref(null)
const paymentStatusChartData = ref(null)
const bookingStatusChartData = ref(null)
const userBaseChartData = ref(null)
const staffWorkloadChartData = ref(null)

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false
}

const horizontalBarOptions = {
  responsive: true,
  maintainAspectRatio: false,
  indexAxis: 'y'
}

const adminStore = useAdminStore()

onMounted(async () => {
  try {
    const token = adminStore.token;

    const response = await axios.get("http://localhost:5001/api/admin/stats", {
      headers: { Authorization: `Bearer ${token}` }
    })

    const result = response.data
    const payload = result.data 

    kpis.value = payload.kpis

    bookingsChartData.value = {
      labels: payload.charts.bookings_over_time.labels,
      datasets: [{
        label: 'Daily Bookings',
        backgroundColor: '#42b883',
        borderColor: '#42b883',
        data: payload.charts.bookings_over_time.values,
        tension: 0.3 
      }]
    }

    popularRoutesChartData.value = {
      labels: payload.charts.most_popular_routes.labels,
      datasets: [{
        label: 'Total Bookings',
        backgroundColor: '#0d6efd', 
        data: payload.charts.most_popular_routes.values
      }]
    }

    paymentStatusChartData.value = {
      labels: payload.charts.payment_status_dist.labels,
      datasets: [{
        backgroundColor: ['#198754', '#ffc107', '#dc3545'], 
        data: payload.charts.payment_status_dist.values
      }]
    }

    bookingStatusChartData.value = {
      labels: payload.charts.booking_status_overview.labels,
      datasets: [{
        backgroundColor: ['#0d6efd', '#dc3545', '#198754'],
        data: payload.charts.booking_status_overview.values
      }]
    }

    userBaseChartData.value = {
      labels: payload.charts.user_base_breakdown.labels,
      datasets: [{
        backgroundColor: ['#6f42c1', '#d63384', '#20c997'], 
        data: payload.charts.user_base_breakdown.values
      }]
    }

    staffWorkloadChartData.value = {
      labels: payload.charts.staff_workload.labels,
      datasets: [{
        label: 'Active Assignments',
        backgroundColor: '#fd7e14', 
        data: payload.charts.staff_workload.values
      }]
    }

  } catch (e) {
        errorMessage.value = e.response?.data?.msg || "";

        adminStore.handleAuthError(errorMessage);

        console.log(`${errorMessage}\n`,e);
  } finally {
    isLoading.value = false
  }
})
</script>

<style scoped>
.canvas-container {
  position: relative;
  height: 300px; 
  width: 100%;
}
</style>