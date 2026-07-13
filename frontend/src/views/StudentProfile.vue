<template>
    <div class="container py-5">

        <div class="row justify-content-center">

            <div class="col-lg-8">

                <div class="card shadow-lg border-0">

                    <div class="card-header bg-primary text-white">
                        <h3 class="mb-0">Student Profile</h3>
                    </div>
                    <div class="card-body p-4">
                        <form @submit.prevent="updateProfile">

                            <div class="mb-3">
                                <label class="form-label fw-semibold"> First Name </label>
                                <input type="text" class="form-control" v-model="student.first_name" >
                            </div>
                            <div class="mb-3">
                                <label class="form-label fw-semibold"> Last Name </label>
                                <input type="text" class="form-control" v-model="student.last_name" >
                            </div>
                            <div class="mb-3">
                                <label class="form-label fw-semibold"> Age </label>
                                <input type="text" class="form-control" v-model="student.age" >
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold"> College </label> 
                                <input type="text" class="form-control" v-model="student.college" >
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold">Department</label> 
                                <input type="text" class="form-control" v-model="student.department" >
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold">CGPA</label> 
                                <input type="text" class="form-control" v-model="student.cgpa" >
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold"> Skills </label> 
                                <textarea rows="5" class="form-control" v-model="student.skills"></textarea>
                            </div>

                            <div class="mb-3">
                                <label class="form-label fw-semibold"> About </label> 
                                <textarea rows="5" class="form-control" v-model="student.about"></textarea>
                            </div>
                            <div class="d-grid">
                                <button type="submit" class="btn btn-primary btn-lg" >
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
const student = ref({
    first_name: '',
    last_name: '',
    age: '',
    college: '',
    department: '',
    cgpa: '',
    skills: '',
    about: ''
})
var is_true = 0

onMounted(async() => {
    const response = await fetch('http://127.0.0.1:5000/api/student_info', {
        method: "GET",
        headers: {
            'Authentication-Token': token,
        },
    })
    if(response.ok) {
        is_true = 1
        const data = await response.json()
        student.value.first_name = data.first_name
        student.value.last_name = data.last_name
        student.value.age = data.age
        student.value.college = data.college
        student.value.department = data.college
        student.value.cgpa = data.cgpa
        student.value.skills = data.skills
        student.value.about = data.about
    }
    else {
        student.value.first_name = ''
        student.value.last_name = ''
        student.value.age = ''
        student.value.college = ''
        student.value.department = ''
        student.value.cgpa = ''
        student.value.skills = ''
        student.value.about = ''
    }
})

const updateProfile = async() => {
    if(student.value.first_name == '' || student.value.age == '' || student.value.college == '' || student.value.department == '' || student.value.cgpa == '') {
        alert("All fields must be filled!")
        return
    }
    const profile_change = {
        first_name: student.value.first_name,
        last_name: student.value.last_name,
        age: student.value.age,
        college: student.value.college,  
        department: student.value.department,  
        cgpa: student.value.cgpa,  
        skills: student.value.skills,
        about: student.value.about  
    }
    if(is_true) {
        const response = await fetch('http://127.0.0.1:5000/api/student_info', {
            method: "PUT",
            headers: {
                'Authentication-Token': token,
                "Content-Type": "application/json",
            },
            body: JSON.stringify(profile_change)
        })
        alert("Profile changed successfully")
        router.push('/student-dashboard')
    }
    else {
        const response = await fetch('http://127.0.0.1:5000/api/student_info', {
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
        router.push('/student-dashboard')
    }

}


</script>