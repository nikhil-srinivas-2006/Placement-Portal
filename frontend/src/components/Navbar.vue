

<template>
    <nav class="navbar navbar-expand-lg bg-body-tertiary">
        <div class="container-fluid">
            <RouterLink class="navbar-brand" >Placement Portal</RouterLink>

            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>

            <div class="collapse navbar-collapse" id="navbarSupportedContent">
                <ul class="navbar-nav me-auto mb-2 mb-lg-0">

                    <li class="nav-item">
                        <a class="nav-link" href="home" @click.prevent="goHome">Home</a>
                    </li>

                    <li class="nav-item" v-if="role === 'student' || role === 'company'">
                        <a class="nav-link" href="profile" @click.prevent="profile">Profile</a>
                    </li>
                    <li class="nav-item" v-if="role === 'admin'">
                        <RouterLink :to="`/admin/drives`" class="nav-link" href="drives">Drives</RouterLink>
                    </li>
                    <li class="nav-item" v-if="role === 'admin'">
                        <RouterLink :to="`/admin/statistics`" class="nav-link" href="stats">Statistics</RouterLink>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="logout" @click.prevent="logout">Logout</a>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
</template>

<script setup>
import { RouterLink} from 'vue-router'
import { useRouter } from 'vue-router'

const router = useRouter()
const role = localStorage.getItem('role')

const logout = async() => {
    const token = localStorage.getItem('token')
    const response = await fetch('http://127.0.0.1:5000/api/logout', {
        method: "POST",
        headers: {
            'Authentication-Token': token
        }
    })
    if(response.ok){
        localStorage.removeItem('token')
        localStorage.removeItem('username')
        localStorage.removeItem('role')
        router.push('/login')
    }
}

const goHome = async() => {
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

const profile = async() => {
    const role = localStorage.getItem('role')
    if(role === 'company') {
        router.push('/company-profile-edit')
    }
    else if(role === 'student'){
        router.push('/student-profile-edit')
    }
}
</script>