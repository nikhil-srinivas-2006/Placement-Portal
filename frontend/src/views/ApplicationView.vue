<template>
    <div class="container py-4">
        <div class="card shadow-sm mb-4">
            <div class="card-body d-flex justify-content-between align-items-center">
                <h2 class="fw-bold mb-0">{{ drive.job_title }}</h2>

                <button type="button" class="btn btn-danger" @click.prevent="enddrive" v-if="drive.active && role === 'company'"> End Drive </button>
                <span v-else class="badge text-bg-danger fs-6" v-if="role === 'company'"> Drive Closed </span>
            </div>
        </div>

        <div class="row mb-4">

            <div class="col-md-4">
                <div class="card text-bg-primary shadow-sm">
                    <div class="card-body text-center">
                        <h6>Total Applications</h6>
                        <h2>{{ applications.length }} </h2>
                    </div>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card text-bg-success shadow-sm">
                    <div class="card-body text-center">
                        <h6>Accepted</h6>
                        <h2>{{ acceptedCount }} </h2>
                    </div>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card text-bg-warning shadow-sm">
                    <div class="card-body text-center">
                        <h6>Pending</h6>
                        <h2>{{ pendingCount }} </h2>
                    </div>
                </div>
            </div>

        </div>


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

                            <tr v-for="application in applications" :key="application.id" > 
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

                                <td><RouterLink :to="`/student/profile/${application.id}`" class="btn btn-outline-info">View</RouterLink></td>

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
import { onMounted, ref, computed } from 'vue'

const route = useRoute()
const router = useRouter()

const id = route.params.id
const role = localStorage.getItem('role')

const applications = ref([])
const drive = ref([])
const token = localStorage.getItem('token')

onMounted(async () => {
    const response = await fetch(`http://127.0.0.1:5000/api/application/info/${id}`, {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(response.ok) {
        applications.value = await response.json()
    }

    const res1 = await fetch(`http://127.0.0.1:5000/api/drive/info/${id}`, {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    }) 
    if(res1.ok) {
        drive.value = await res1.json()
        console.log(drive)
    }
})

const acceptedCount = computed(() =>
    applications.value.filter(app => app.status === 'Accepted').length
)

const pendingCount = computed(() =>
    applications.value.filter(app => app.status === 'Pending').length
)

const enddrive = async() => {
    const res = await fetch(`http://127.0.0.1:5000/api/drive/info/${id}`, {
        method: "PUT",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(res.ok) {
        const msg = await res.json()
        alert(msg.message)
        is_active = 0
    }
}

const goBack = () => {
    
    if(role === 'admin') {
        router.push('/admin/drives')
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