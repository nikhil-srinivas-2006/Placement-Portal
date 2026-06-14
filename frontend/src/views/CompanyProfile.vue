<template>
    <div class="container py-5">

        <div class="row justify-content-center">

            <div class="col-lg-8">

                <div class="card shadow-lg border-0">

                    <div class="card-header bg-primary text-white">
                        <h3 class="mb-0">Company Profile</h3>
                    </div>

                    <div class="card-body p-4">

                        <form @submit.prevent="updateProfile">

                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    Company Name
                                </label>

                                <input
                                    type="text"
                                    class="form-control"
                                    v-model="company.name"
                                >
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    Industry
                                </label>

                                <input
                                    type="text"
                                    class="form-control"
                                    v-model="company.industry"
                                >
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    Location
                                </label>

                                <input
                                    type="text"
                                    class="form-control"
                                    v-model="company.location"
                                >
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold">
                                    About Company
                                </label>

                                <textarea
                                    rows="5"
                                    class="form-control"
                                    v-model="company.about"
                                ></textarea>
                            </div>

                            <div class="mb-4">
                                <label class="form-label fw-semibold">
                                    Approval Status
                                </label>

                                <div>
                                    <span
                                        class="badge fs-6"
                                        :class="company.approved ? 'text-bg-success' : 'text-bg-warning'"
                                    >
                                        {{ company.approved ? 'Approved' : 'Pending Approval' }}
                                    </span>
                                </div>
                            </div>

                            <div class="d-grid">
                                <button
                                    type="submit"
                                    class="btn btn-primary btn-lg"
                                >
                                    Save Changes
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
import { useRouter } from 'vue-router';
import { ref } from 'vue';
import { onMounted } from 'vue';

const router = useRouter()
const token = localStorage.getItem('token')
var is_true = 0
const company = ref({
    name: '',
    industry: '',
    location: '',
    about: '',
    approved: false
})
onMounted(async() => {
    const response = await fetch('http://127.0.0.1:5000/api/company_info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        }
    })
    if(response.ok) {
        is_true = 1
        const data = await response.json()
        console.log(data)
        company.value.name = data.name
        company.value.location = data.location
        company.value.industry = data.industry
        company.value.about = data.about
        company.value.approved = data.approved
        console.log(company)
    }
    else {
        company.value.name = ''
        company.value.location = ''
        company.value.industry = ''
        company.value.about = ''
        company.value.approved = ''
    }
})

const updateProfile = async() => {
    if(company.name == '' || company.location == '' || company.industry == '') {
        alert("All fields must be filled!")
        return
    }
    const profile_change = {
        company_name: company.value.name,
        location: company.value.location,
        industry: company.value.industry,
        about: company.value.about
    }
    if(is_true) {
        const response = await fetch('http://127.0.0.1:5000/api/company_info', {
            method: "PUT",
            headers: {
                'Authentication-Token': token,
                "Content-Type": "application/json",
            },
            body: JSON.stringify(profile_change)
        })
        alert("Profile changed successfully")
        router.push('/company-dashboard')
    }
    else {
        const response = await fetch('http://127.0.0.1:5000/api/company_info', {
            method: "POST",
            headers: {
                'Authentication-Token': token,
                "Content-Type": "application/json",
            },
            body: JSON.stringify(profile_change)
        })
        const data = await response.json()
        console.log(data)
        alert("Profile set successfully")
        router.push('/company-dashboard')
    }

}

</script>