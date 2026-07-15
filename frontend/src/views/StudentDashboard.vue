<template>
    <div class="container mt-4"> 
        <div class="d-flex justify-content-between align-items-center "> 
            <h1 class="mb-4">Student Dashboard</h1> 
        </div>

        <div class="row mb-4">
            <div class="col-md-6">
                <div class="card text-bg-primary shadow-sm">
                    <div class="card-body">
                        <h5 class="card-title">Drives</h5>
                        <h2>{{ ongoing.length }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-md-6">
                <div class="card text-bg-success shadow-sm">
                    <div class="card-body">
                        <h5 class="card-title">Applied</h5>
                        <h2 v-if="applications.length > 0">{{  applications.length }}</h2>
                        <h2 v-else>0</h2>
                    </div>
                </div>
            </div> 
        </div>

        <div class="card shadow-sm mb-4">
            <div class="card-header">
                <h4 class="mb-0">Ongoing Drives</h4>
            </div> 
            <div class="card-body">
                <table class="table table-striped table-hover"> 
                    <thead>
                        <tr>
                            <th>Company Name</th>
                            <th>Job Title</th>
                            <th>Location</th>
                            <th>Eligibility</th>
                            <th>Action</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="drive in ongoing":key="ongoing.id">
                            <td>{{ drive.company_name }}</td>
                            <td>{{ drive.job_title }}</td>
                            <td>{{ drive.location }}</td>
                            <td>{{ drive.eligibility }}</td>
                            <td>
                                <RouterLink :to="`/drive/${drive.id}`" class="btn btn-outline-info">View</RouterLink>
                            </td>
                        </tr>
                    </tbody>

                </table>
            </div>
        </div>

        <div class="card shadow-sm">
            <div class="card-header">
                <h4 class="mb-0">Applied</h4>
            </div>

            <div class="card-body">
                <table class="table table-striped table-hover">

                    <thead>
                        <tr>
                            <th>Company Name</th>
                            <th>Job Title</th>
                            <th>Location</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="application in applications":key="application.id">
                            <td>{{ application.company_name }}</td>
                            <td>{{ application.job_title }}</td>
                            <td>{{ application.location }}</td>
                            <td>
                                <span
                                    class="badge"
                                    :class="{
                                        'text-bg-warning': application.status === 'Pending',
                                        'text-bg-success': application.status === 'Accepted',
                                        'text-bg-danger': application.status === 'Rejected'
                                    }"
                                >
                                    {{ application.status }}
                                </span>
                            </td>
                            <td><button type="button" class="btn btn-outline-danger" @click.prevent="withdrawapplication(application.id)" v-if="application.status == 'Pending'">Withdraw</button>
                                <RouterLink :to="`/drive/${application.drive_id}`" class="btn btn-outline-info" v-if="application.status == 'Accepted' || application.status == 'Rejected'">View</RouterLink>
                            </td>
                            
                        </tr>
                    </tbody>

                </table>
            </div>
        </div>
    </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';

const drives = ref([])
const ongoing = ref([])
const completed = ref([])
const applications = ref([])
const msg = ref([])
const token = localStorage.getItem('token')

onMounted(async () => {
    const response = await fetch('http://127.0.0.1:5000/api/drive/info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(response.ok){
        drives.value = await response.json()
    }
    const res = await fetch('http://127.0.0.1:5000/api/application/info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        }
    })
    applications.value = await res.json()
    const appliedDriveIds = applications.value.map(app => app.drive_id)
    ongoing.value = drives.value.filter(
        drive => drive.active && !appliedDriveIds.includes(drive.id)
    )

    completed.value = drives.value.filter(
        drive => !drive.active
    )
    })

const withdrawapplication = async(application_id) => {
    const confirmed = confirm("Are you sure you want to withdraw this application")
    if(!confirmed){
        return
    }
    const withdrawn = await fetch('http://127.0.0.1:5000/api/application/info', {
        method: "DELETE",
        headers: {
            "Content-Type": "application/json",
            'Authentication-Token': token,
        },
        body: JSON.stringify({application_id: application_id}),
    })
    msg.value = await withdrawn.json()
    if(withdrawn.ok) {
        alert(msg.value.message)
        location.reload()
    }
    else {
        alert(msg.value.message)
    }
}
</script>