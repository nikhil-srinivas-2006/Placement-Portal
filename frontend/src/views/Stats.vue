<template>
    <div class="container py-4">

        <!-- Heading -->
        <div class="mb-4">
            <h2 class="fw-bold">Placement Statistics</h2>
        </div>

        <!-- Summary Cards -->
        <div class="row g-3">

            <div class="col-lg-3 col-md-6">
                <div class="card bg-primary text-white shadow border-0">
                    <div class="card-body">
                        <h5 class="fw-bold">Students</h5>
                        <h2 class="mb-0">{{ stats.students }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-lg-3 col-md-6">
                <div class="card bg-success text-white shadow border-0">
                    <div class="card-body">
                        <h5 class="fw-bold">Companies</h5>
                        <h2 class="mb-0">{{ stats.companies }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-lg-3 col-md-6">
                <div class="card bg-warning text-white shadow border-0">
                    <div class="card-body">
                        <h5 class="fw-bold">Drives</h5>
                        <h2 class="mb-0">{{ stats.drives }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-lg-3 col-md-6">
                <div class="card bg-danger text-white shadow border-0">
                    <div class="card-body">
                        <h5 class="fw-bold">Applications</h5>
                        <h2 class="mb-0">{{ stats.applications }}</h2>
                    </div>
                </div>
            </div>

        </div>

        <!-- Drive Statistics -->
        <div class="row mt-4 g-4">

            <div class="col-md-4">
                <div class="card shadow-sm">
                    <div class="card-header fw-bold">
                        Drive Statistics
                    </div>

                    <div class="card-body">

                        <div class="d-flex justify-content-between mb-3">
                            <span>Active Drives</span>
                            <span class="badge text-bg-success">
                                {{ stats.active_drives }}
                            </span>
                        </div>

                        <div class="d-flex justify-content-between">
                            <span>Closed Drives</span>
                            <span class="badge text-bg-danger">
                                {{ stats.closed_drives }}
                            </span>
                        </div>

                    </div>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card shadow-sm">
                    <div class="card-header fw-bold">
                        Application Statistics
                    </div>

                    <div class="card-body">

                        <div class="d-flex justify-content-between mb-3">
                            <span>Pending</span>
                            <span class="badge text-bg-warning">
                                {{ stats.pending }}
                            </span>
                        </div>

                        <div class="d-flex justify-content-between mb-3">
                            <span>Accepted</span>
                            <span class="badge text-bg-success">
                                {{ stats.accepted }}
                            </span>
                        </div>

                        <div class="d-flex justify-content-between">
                            <span>Rejected</span>
                            <span class="badge text-bg-danger">
                                {{ stats.rejected }}
                            </span>
                        </div>

                    </div>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card shadow-sm">
                    <div class="card-header fw-bold">
                        Salary Statistics
                    </div>

                    <div class="card-body">

                        <div class="d-flex justify-content-between mb-3">
                            <span>Highest Package</span>
                            <span class="fw-bold">
                                ₹ {{ stats.highest_salary }}
                            </span>
                        </div>

                        <div class="d-flex justify-content-between">
                            <span>Average Package</span>
                            <span class="fw-bold">
                                ₹ {{ stats.average_salary }}
                            </span>
                        </div>

                    </div>
                </div>
            </div>

        </div>

        <!-- Chart Placeholders -->
        <div class="row mt-4 g-4">

            <div class="col-lg-6">
                <div class="card shadow-sm h-100">

                    <div class="card-header fw-bold">
                        Applications by Status
                    </div>

                    <div class="card-body d-flex justify-content-center align-items-center"
                        style="height:300px;">

                        <canvas id="applicationChart"></canvas>

                    </div>

                </div>
            </div>

            <div class="col-lg-6">
                <div class="card shadow-sm h-100">

                    <div class="card-header fw-bold">
                        Drives Conducted Per Company
                    </div>

                    <div class="card-body d-flex justify-content-center align-items-center"
                        style="height:300px;">

                        <canvas id="companyChart"></canvas>

                    </div>

                </div>
            </div>

        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import Chart from 'chart.js/auto'

const token = localStorage.getItem('token')
const companies = ref([])
const stats = ref({
    students: 0,
    companies: 0,
    drives: 0,
    applications: 0,
    active_drives: 0,
    closed_drives: 0,
    pending: 0,
    accepted: 0,
    rejected: 0,
    highest_salary: 0,
    average_salary: 0,
    approved_companies: 0,
    pending_companies: 0,
    placed_students: 0,
    placement_percentage: 0
})

onMounted(async () => {

    const response = await fetch("http://127.0.0.1:5000/api/statistics", {
        headers: {
            "Authentication-Token": token
        }
    })

    if(response.ok){
        stats.value = await response.json()
        console.log(stats)
    }
    else{
        alert("Unable to load statistics.")
    }

    new Chart(document.getElementById('applicationChart'), {
        type: 'pie',
        data: {
            labels: ['Pending', 'Accepted', 'Rejected'],
            datasets: [{
                data: [
                    stats.value.pending,
                    stats.value.accepted,
                    stats.value.rejected
                ]
            }]
        }
    })

    new Chart(document.getElementById('companyChart'), {
        type: 'bar',
        data: {
            labels: stats.value.company_stats.map(c => c.name),
            datasets: [{
                label: 'Drives',
                data: stats.value.company_stats.map(c => c.drives)
            }]
        }
    })
})
</script>