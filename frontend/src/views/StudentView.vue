<template>
    <div class="container py-5">

        <div class="row justify-content-center">

            <div class="col-lg-10">

                <div class="card shadow-sm mb-4">

                    <div class="card-body">

                        <div class="d-flex justify-content-between align-items-center">

                            <div>
                                <h2 class="fw-bold mb-1">
                                    {{ student.first_name }} {{ student.last_name }}
                                </h2>
                            </div>

                        </div>

                    </div>

                </div>

                <div class="row">

                    <!-- Left Column -->
                    <div class="col-lg-4">

                        <div class="card shadow-sm mb-4">

                            <div class="card-header">
                                <h5 class="mb-0">Basic Information</h5>
                            </div>

                            <div class="card-body">

                                <p>
                                    <strong>Age</strong><br>
                                    {{ student.age }}
                                </p>

                                <hr>

                                <p>
                                    <strong>College</strong><br>
                                    {{ student.college }}
                                </p>

                                <hr>

                                <p>
                                    <strong>Department</strong><br>
                                    {{ student.department }}
                                </p>

                                <hr>

                                <p class="mb-0">
                                    <strong>CGPA</strong><br>
                                    {{ student.cgpa }}
                                </p>

                            </div>

                        </div>

                    </div>

                    <!-- Right Column -->
                    <div class="col-lg-8">

                        <!-- Skills -->
                        <div class="card shadow-sm mb-4">

                            <div class="card-header">
                                <h5 class="mb-0">Skills</h5>
                            </div>

                            <div class="card-body">

                                <p class="mb-0">
                                    {{ student.skills }}
                                </p>

                            </div>

                        </div>

                        <!-- About -->
                        <div class="card shadow-sm">

                            <div class="card-header">
                                <h5 class="mb-0">About</h5>
                            </div>

                            <div class="card-body">

                                <p class="mb-0">
                                    {{ student.about }}
                                </p>

                            </div>

                        </div>

                    </div>

                </div>
                <div class="card shadow-sm mt-4">
    <div class="card-body">

        <div class="d-flex justify-content-between">

            <button
                class="btn btn-outline-secondary"
                @click.prevent="goBack"
            >
                ← Back
            </button>

            <div>

                <button
                    class="btn btn-success me-2"
                    @click="acceptApplication"
                    v-if="application && application.status === 'Pending' && role === 'company'"
                >
                    ✓ Accept
                </button>

                <button
                    class="btn btn-danger"
                    @click="rejectApplication"
                    v-if="application && application.status === 'Pending' && role === 'company'"
                >
                    ✗ Reject
                </button>

                <span
                    v-else
                    class="badge fs-6"
                    :class="application.status === 'Accepted'
                        ? 'text-bg-success'
                        : 'text-bg-danger'"
                >
                    {{ application.status }}
                </span>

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
import { useRoute, useRouter } from 'vue-router'
const router = useRouter()
const token = localStorage.getItem('token')
const role = localStorage.getItem('role')
const route = useRoute()
const student = ref([])
const application = ref([])
const id = route.params.id
onMounted(async () => {
    
    const res = await fetch(`http://127.0.0.1:5000/api/application/${id}`, {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(res.ok) {
        const data = await res.json()
        application.value = data[0]
    }
    const stud_id = application.value.student_id
    const response = await fetch(`http://127.0.0.1:5000/api/student/info/${stud_id}`, {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(response.ok) {
        student.value = await response.json()
    }
})

const acceptApplication = async() => {
    const accept = await fetch(`http://127.0.0.1:5000/api/application/${id}`, {
        method: "PUT",
        headers: {
            'Authentication-Token': token,
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            'status': 'Accepted'
        })
    })
    if(accept.ok) {
        const msg = await accept.json()
        alert(msg.message)
        location.reload()
    }
}

const rejectApplication = async() => {
    const reject = await fetch(`http://127.0.0.1:5000/api/application/${id}`, {
        method: "PUT",
        headers: {
            'Authentication-Token': token,
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            'status': 'Rejected'
        })
    })
    if(reject.ok) {
        const msg = await reject.json()
        alert(msg.message)
        location.reload()
    }
}

const goBack = () => {
    router.push(`/drive/${application.value.drive_id}/applications`)
}
</script>