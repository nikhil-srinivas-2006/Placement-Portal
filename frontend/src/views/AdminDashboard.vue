<template>
    <div class="container mt-4">

        <h1 class="mb-4">Welcome Admin</h1>

        <div class="row mb-4">

            <div class="col-md-6">
                <div class="card text-bg-primary shadow-sm">
                    <div class="card-body">
                        <h5 class="card-title">Students</h5>
                        <h2>{{ students.length }}</h2>
                    </div>
                </div>
            </div>

            <div class="col-md-6">
                <div class="card text-bg-success shadow-sm">
                    <div class="card-body">
                        <h5 class="card-title">Companies</h5>
                        <h2>{{ companies.length }}</h2>
                    </div>
                </div>
            </div>

        </div>

        <div class="card shadow-sm mb-4">
            <div class="card-header">
                <h4 class="mb-0">Registered Students</h4>
            </div>

            <div class="card-body">
                <table class="table table-striped table-hover">

                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Name</th>
                            <th>College</th>
                            <th>Department</th>
                            <th>Age</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="student in students"
                            :key="student.id"
                        >
                            <td>{{ student.id }}</td>
                            <td>{{ student.name }}</td>
                            <td>{{ student.college }}</td>
                            <td>{{ student.department }}</td>
                            <td>{{ student.age }}</td>
                        </tr>
                    </tbody>

                </table>
            </div>
        </div>

        <div class="card shadow-sm mb-4">
            <div class="card-header">
                <h4 class="mb-0">Registered Companies</h4>
            </div>

            <div class="card-body">
                <table class="table table-striped table-hover">

                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Company</th>
                            <th>Industry</th>
                            <th>Location</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="company in approvedCompanies"
                            :key="company.id"
                        >
                            <td>{{ company.id }}</td>
                            <td>{{ company.name }}</td>
                            <td>{{ company.industry }}</td>
                            <td>{{ company.location }}</td>
                            <td>
                                <span class="badge text-bg-success">
                                    Approved
                                </span>
                            </td>
                            <td>
                                <button type="button" class="btn btn-outline-danger" @click.prevent="Blacklist(company.id)">
                                    Blacklist
                                </button>
                            </td>
                        </tr>
                    </tbody>

                </table>
            </div>
        </div>

        <div class="card shadow-sm">
            <div class="card-header">
                <h4 class="mb-0">Company Applicants</h4>
            </div>

            <div class="card-body">
                <table class="table table-striped table-hover">

                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Company</th>
                            <th>Industry</th>
                            <th>Location</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="company in pendingCompanies"
                            :key="company.id"
                        >
                            <td>{{ company.id }}</td>
                            <td>{{ company.name }}</td>
                            <td>{{ company.industry }}</td>
                            <td>{{ company.location }}</td>
                            <td>
                                <span class="badge text-bg-warning">
                                    Pending
                                </span>
                            </td>
                            <td>
                                <button type="button" class="btn btn-outline-success" @click.prevent="approveCompany(company.id)">
                                    Approve
                                </button>
                            </td>
                        </tr>
                    </tbody>

                </table>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'

const students = ref([])
const companies = ref([])
const token = localStorage.getItem('token')
const approvedCompanies = computed(() => companies.value.filter(company => company.approved))
const pendingCompanies = computed(() => companies.value.filter(company => !company.approved))

onMounted(async () => {
    const stud_response = await fetch('http://127.0.0.1:5000/api/student/info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        }
    })
    const stud_data = await stud_response.json()
    students.value = stud_data 

    const comp_response = await fetch('http://127.0.0.1:5000/api/company/info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        }
    })
    const comp_data = await comp_response.json()
    companies.value = comp_data
})

const approveCompany = async(company_id) => {
    const approve = await fetch('http://127.0.0.1:5000/api/company/info', {
        method: "PUT",
        headers: {
            'Authentication-Token': token,
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            'approved': 1,
            'company_id': company_id
        })
    })
    if(approve.ok) {
        location.reload()
    }
}

const Blacklist = async(company_id) => {
    const approve = await fetch('http://127.0.0.1:5000/api/company/info', {
        method: "PUT",
        headers: {
            'Authentication-Token': token,
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            'approved': 0,
            'company_id': company_id
        })
    })
    if(approve.ok) {
        location.reload()
    }
}
</script>