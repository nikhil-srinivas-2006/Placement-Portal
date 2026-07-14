<template>
    <div class="container py-5">
        <div class="row justify-content-center">
            <div class="col-lg-8">
                <div class="card border-0">
                    <div class="">
                        <h3 class="mb-0">Create Placement Drive</h3>
                    </div>
                    <div class="card-body p-4">
                        <form @submit.prevent="createdrive">
                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    Job Title
                                </label>

                                <input
                                    type="text"
                                    class="form-control form-control-lg"
                                    v-model="drive.job_title"
                                    required
                                >
                            </div>
                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    Job Description
                                </label>

                                <textarea
                                    rows="5"
                                    class="form-control"
                                    placeholder="Describe the job role..."
                                    v-model="drive.description"
                                    required
                                ></textarea>
                            </div>
                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    Location
                                </label>

                                <input
                                    type="text"
                                    class="form-control form-control-lg"
                                    v-model="drive.location"
                                    required
                                >
                            </div>
                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    Eligibility
                                </label>

                                <input
                                    type="text"
                                    class="form-control form-control-lg"
                                    v-model="drive.eligibility"
                                    required
                                >
                            </div>
                            <div class="mb-4">
                                <label class="form-label fw-semibold">
                                    Salary Package
                                </label>

                                <input
                                    type="text"
                                    class="form-control form-control-lg"
                                    v-model="drive.salary"
                                    required
                                >
                            </div>
                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    Deadline
                                </label>

                                <input
                                    type="text"
                                    class="form-control form-control-lg"
                                    v-model="drive.deadline"
                                    required
                                >
                            </div>

                            <div class="d-grid">
                                <button
                                    type="submit"
                                    class="btn btn-primary btn-lg"
                                >
                                    Create Drive
                                </button>
                            </div>

                        </form>

                    </div>

                </div>

            </div>

        </div>

    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const token = localStorage.getItem('token')
const drive = ref({
    job_title: '',
    description: '',
    location: '',
    eligibility: '',
    salary: '',
    deadline: ''
})
var approved = 0

onMounted(async () => {
    const res = async(company_id) => {
    const approve = await fetch('http://127.0.0.1:5000/api/company/info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(approve.ok) {
        const data = await res.json()
        if(data.approved == 1) {
            approved = 1
        }
    }
}
})

const createdrive = async() => {
    if(approved == 1) {
        if(drive.value.job_title === '' || drive.value.location === '' || drive.value.eligibility === '') {
        alert("All fields must be filled!")
        return
    }
    const response = await fetch('http://127.0.0.1:5000/api/drive/info', {
        method: "POST",
        headers: {
            'Authentication-Token': token,
            "Content-Type": "application/json",
        },
        body: JSON.stringify(drive.value)
    })
    if(response.ok) {
        alert("Drive created!")
        router.push('/company-dashboard')
    }
    else {
        const msg = response.json()
        alert(msg.message)
    }
    }
    else {
        alert('Profile not verified by admin!')
    }
}
</script>