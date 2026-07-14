<template>
    <div class="container mt-4">

        <div class="d-flex justify-content-between align-items-center ">

            <h1 class="mb-4">Drives</h1>

        </div>

        <div class="row mb-4">
            <div class="col-md-6">
                <div class="card text-bg-primary shadow-sm">
                    <div class="card-body">
                        <h5 class="card-title">Ongoing Drives</h5>
                        <h2>{{ ongoing.length }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-md-6">
                <div class="card text-bg-success shadow-sm">
                    <div class="card-body">
                        <h5 class="card-title">Completed Drives</h5>
                        <h2>{{ completed.length }}</h2>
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
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr v-for="drive in ongoing":key="drive.id">
                            <td>{{ drive.company_name }}</td>
                            <td>{{ drive.job_title }}</td>
                            <td>{{ drive.location }}</td>
                            <td>{{ drive.eligibility }}</td>
                            <td>
                                <RouterLink :to="`/drive/${drive.id}/applications`" class="btn btn-outline-info">View</RouterLink>
                            </td>
                        </tr>
                    </tbody>

                </table>
            </div>
        </div>

        <div class="card shadow-sm">
            <div class="card-header">
                <h4 class="mb-0">Completed Drives</h4>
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
                        <tr v-for="drive in completed":key="completed.id">
                            <td>{{ drive.company_name }}</td>
                            <td>{{ drive.job_title }}</td>
                            <td>{{ drive.location }}</td>
                            <td>{{ drive.eligibility }}</td>
                            <td><RouterLink :to="`/drive/${drive.id}/applications`" class="btn btn-outline-info">View</RouterLink></td>
                            <td>
                            </td>
                        </tr>
                    </tbody>

                </table>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
const router = useRouter()

const drives = ref([])
const ongoing = ref([])
const completed = ref([])
const token = localStorage.getItem('token')

onMounted(async () => {
    const response = await fetch('http://127.0.0.1:5000/api/drive/info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        }
    })
    if(response.ok){
        drives.value = await response.json()
        ongoing.value = drives.value.filter(drive => drive.active)
        completed.value = drives.value.filter(drive => !drive.active)
        console.log(drives)
    }
    
})

const create = async() => {
    router.push('/create-drive')
}

const viewapplication = async() => {
    router.push('/application-view')
}
</script>