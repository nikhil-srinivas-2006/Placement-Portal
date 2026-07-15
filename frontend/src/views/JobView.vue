<template>
    <div class="container py-5">
        <div class="row justify-content-center">
            <div class="col-lg-10">
                <div class="card shadow-lg border-0">
                    <div class="card-header bg-primary text-white p-4">
                        <h2 class="mb-1">
                            {{ drive.company_name }}
                        </h2>
                    </div>
                    <div class="card-body p-4">
                        <div class="mb-4">
                            <h5> About Company  </h5>

                            <div class="card bg-white border-0">
                                <div class="card-body">
                                    {{ drive.about }}
                                </div>
                            </div>

                        </div>
                        <h3 class="fs-4"> Role: {{ drive.job_title }} </h3> 
                        <div class="row g-4 mb-4">

                            <div class="col-md-6">
                                <div class="card h-100 border">
                                    <div class="card-body">
                                        <h6 class="text-muted">Location</h6>
                                        <p class="fs-5 mb-0"> {{ drive.location }} </p>
                                    </div>
                                </div>
                            </div>

                            <div class="col-md-6">
                                <div class="card h-100 border">
                                    <div class="card-body">
                                        <h6 class="text-muted">Salary Package</h6>
                                        <p class="fs-5 mb-0"> {{ drive.salary }} </p>
                                    </div>
                                </div>
                            </div>

                        </div>
                        <div class="mb-4">

                            <h5> Eligibility Criteria </h5>

                            <div class="card bg-white border-0">
                                <div class="card-body"> {{ drive.eligibility }} </div>
                            </div>

                        </div>
                        <div class="mb-4">
                            <h5> Job Description </h5>

                            <div class="card bg-white border-0">
                                <div class="card-body">
                                    {{ drive.description }}
                                </div>
                            </div>

                        </div>
                        <div class="mb-4">
                            <h5> Deadline </h5>

                            <div class="card bg-white border-0">
                                <div class="card-body">
                                    {{ drive.deadline }}
                                </div>
                            </div>

                        </div>
                        <div class="d-flex justify-content-between mt-5">
                            <a href="home" class="btn btn-outline-primary btn-lg" @click.prevent="goBack">← Back</a>
                            <button class="btn btn-success btn-lg px-5" @click.prevent="applyToDrive" v-if="!alreadyApplied"> Apply Now </button>
                            <div v-else>
                                <span class="badge ms-3"
                                    :class="{
                                        'text-bg-warning': applicationStatus === 'Pending',
                                        'text-bg-success': applicationStatus === 'Accepted',
                                        'text-bg-danger': applicationStatus === 'Rejected'
                                    }"
                                >
                                    {{ applicationStatus }}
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
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

const router = useRouter()
const route = useRoute()
const drive = ref([])
const student = ref([])
const applications = ref([])
const driveId = route.params.id
const alreadyApplied = ref(false)
const applicationStatus = ref("")
const token = localStorage.getItem('token')
onMounted(async() => {
    const drive_response = await fetch(`http://127.0.0.1:5000/api/drive/info/${driveId}`, {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(drive_response.ok) {
        drive.value = await drive_response.json()
    }
    
    const res = await fetch('http://127.0.0.1:5000/api/application/info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(res.ok){
        applications.value = await res.json()
        const application = applications.value.find(
            app => app.drive_id === drive.value.id
        )

        if (application) {
            alreadyApplied.value = true
            applicationStatus.value = application.status
        }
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

const applyToDrive = async() => {
    const student_response = await fetch('http://127.0.0.1:5000/api/student/info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    student.value = await student_response.json()
    const apply = await fetch('http://127.0.0.1:5000/api/application/info', {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            'Authentication-Token': token,
        },
        body: JSON.stringify({drive_id: drive.value.id,})
    })
    const status = await apply.json()
    if(status.ok) {
        alert(status.message)
        location.reload()
        
    }
    else {
        alert(status.message)
    }
}
</script>