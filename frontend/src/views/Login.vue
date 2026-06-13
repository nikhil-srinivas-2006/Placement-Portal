<template>
  <div class="container-fluid min-vh-100 bg-light">
    <div class="row min-vh-100 justify-content-center align-items-center">
      <div class="col-11 col-sm-8 col-md-6 col-lg-4">
        <div class="card shadow-lg border-0">
          <div class="card-body p-5">
            <div class="text-center mb-4">
              <h1 class="h3 fw-bold">Welcome Back</h1>
              <p class="text-muted mb-0">Sign in to your account</p>
            </div>
            <form @submit.prevent="login">
              <div class="mb-3">
                <label class="form-label fw-semibold">Username</label>
                <input type="text" class="form-control form-control-lg" placeholder="Enter username" v-model="username">
              </div>
              <div class="mb-4">
                <label class="form-label fw-semibold">Password</label>
                <input type="password" class="form-control form-control-lg" placeholder="Enter password" v-model="password">
              </div>
              <div class="d-grid mb-3">
                <button type="submit" class="btn btn-primary btn-lg">Login</button>
              </div>
            </form>
            <hr>
            <div class="text-center">
              <span class="text-muted">Don't have an account?</span>
              <router-link to="/register" class="text-decoration-none fw-semibold ms-1">Register</router-link>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>


<script setup>
import {ref} from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter()
const username = ref('');
const password = ref('');

async function login() {
    if(username.value === '' || password.value === ''){
        alert("Please fill all fields");
        return;
    }
    const user = {
        username: username.value,
        password: password.value
    }

    const response = await fetch('http://127.0.0.1:5000/api/login', {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(user)
    });
    console.log(response);

    if(!response.ok) {
        const data = await response.json();
        console.error(data);
        alert(`Login failed: ${data.message}`);
        return;
    }
    else {
        const data = await response.json();
        console.log(data);
        alert("Login successful");
        localStorage.setItem('token', data.auth_token);
        localStorage.setItem('role', data.user.roles[0]);
        localStorage.setItem('username', data.user.username);
        const role = data.user.roles[0];
        if(role === 'admin') {
          router.push('/admin-dashboard')
        }
        else if(role === 'company') {
          router.push('/company-dashboard')
        }
        else if(role === 'student') {
          router.push('/student-dashboard')
        }
        return;
    }
}
</script>