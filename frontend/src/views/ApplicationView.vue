<template>
    <div class="container py-4">

        <!-- Header -->
        <div class="card shadow-sm mb-4">
            <div class="card-body">

                <h2 class="fw-bold mb-1">Title Here</h2>


            </div>
        </div>

        <!-- Statistics -->
        <div class="row mb-4">

            <div class="col-md-4">
                <div class="card text-bg-primary shadow-sm">
                    <div class="card-body text-center">
                        <h6>Total Applications</h6>
                        <h2> </h2>
                    </div>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card text-bg-success shadow-sm">
                    <div class="card-body text-center">
                        <h6>Accepted</h6>
                        <h2> </h2>
                    </div>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card text-bg-warning shadow-sm">
                    <div class="card-body text-center">
                        <h6>Pending</h6>
                        <h2> </h2>
                    </div>
                </div>
            </div>

        </div>

        <!-- Applicants Table -->
        <div class="card shadow-sm">

            <div class="card-header">
                <h4 class="mb-0">Applicants</h4>
            </div>

            <div class="card-body">

                <div class="table-responsive">

                    <table class="table table-hover align-middle">

                        <thead class="table-light">

                            <tr>
                                <th>Name</th>
                                <th>College</th>
                                <th>CGPA</th>
                                <th>Status</th>
                                <th width="220">Actions</th>
                            </tr>

                        </thead>

                        <tbody>

                            <tr
                                v-for="application in applications"
                                :key="application.id"
                            >


                                <td>
                                    {{ application.student_name }}
                                </td>

                                <td>
                                    {{ application.college }}
                                </td>

                                <td>
                                    {{ application.cgpa }}
                                </td>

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

                                <td>

                                    <button
                                        class="btn btn-outline-primary btn-sm me-2"
                                    >
                                        View Profile
                                    </button>
                                </td>

                            </tr>

                        </tbody>

                    </table>

                </div>

            </div>

        </div>

        <div class="mt-4">

            <a href="home" class="btn btn-outline-primary" @click.prevent="goBack" > ← Back </a>

        </div>

    </div>
</template>

<script setup>
import { useRoute, useRouter } from 'vue-router'
import { onMounted, ref } from 'vue'

const route = useRoute()
const router = useRouter()

const id = route.params.id
console.log(id)

const applications = ref([])
const token = localStorage.getItem('token')

onMounted(async () => {
    const response = await fetch(`http://127.0.0.1:5000/api/application_info/${id}`, {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(response.ok) {
        applications.value = await response.json()
        console.log(applications)
    }
})

const goBack = () => {
    const role = localStorage.getItem('role')
    if(role === 'admin') {
        router.push('/admin-dashboard')
    }
    else if(role === 'company') {
        router.push('/company-dashboard')
    }
    else if(role === 'student') {
        router.push('/student-dashboard')
    }
    else {
        router.push('/')
    }
}

</script>