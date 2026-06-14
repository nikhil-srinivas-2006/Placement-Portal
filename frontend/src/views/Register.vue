<template>
  <div class="container-fluid min-vh-100 bg-light">
    <div class="row min-vh-100 justify-content-center align-items-center">
      <div class="col-11 col-sm-8 col-md-6 col-lg-4">
        <div class="card shadow-lg border-0">
          <div class="card-body p-5">
            <div class="text-center mb-4">
              <h1 class="h3 fw-bold">Create Account</h1>
            </div>
            <form @submit.prevent="register">
                <div class="mb-4">
                    <label class="form-label fw-semibold d-block mb-3">Register As</label>
                    <div class="btn-group w-100" role="group" aria-label="Account Type">
                        <input type="radio" class="btn-check" name="role" id="student" value="student" v-model="role" autocomplete="off" >
                        <label class="btn btn-outline-primary" for="student" > Student </label>
                        <input type="radio" class="btn-check" name="role" id="company" value="company" v-model="role" autocomplete="off" >
                        <label class="btn btn-outline-primary" for="company" > Company </label>
                    </div>
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold">Username</label>
                    <input type="text" class="form-control form-control-lg" placeholder="Choose a username" v-model="username" required>
                </div>
                <div class="mb-3">
                    <label class="form-label fw-semibold">Email</label>
                    <input type="email" class="form-control form-control-lg" placeholder="Enter your email" v-model="email" required>
                </div>
                <div class="mb-4">
                    <label class="form-label fw-semibold">Password</label>
                    <input type="password" class="form-control form-control-lg" placeholder="Create a password" v-model="password" required>
                </div>
                <div class="d-grid mb-3">
                    <button type="submit" class="btn btn-primary btn-lg">Register</button>
                </div>
            </form>
            <hr>
            <div class="text-center">
              <span class="text-muted"> Already have an account? </span>
                <router-link to="/login" class="text-decoration-none fw-semibold ms-1" > Login </router-link>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const username = ref('')
const email = ref('')
const password = ref('')
const role = ref('')

const register = async () => {
  if(username.value === '' || email.value === '' || password.value === '') {
    alert('All fields must be filled');
    return
  }
  const user = {
    username: username.value,
    email: email.value,
    password: password.value,
    role: role.value
  }
  const response = await fetch('http://127.0.0.1:5000/api/register', {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(user)
    });
    if(!response.ok) {
        const data = await response.json();
        alert(`Registration failed: ${data.message}`);
        return;
    }
    else {
        const data = await response.json();
        alert('Registration successful');
    }

  const login = await fetch('http://127.0.0.1:5000/api/login', {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(user)
    });
    console.log(login);

    if(!login.ok) {
        const data = await login.json();
        console.error(data);
        alert(`Login failed: ${data.message}`);
        return;
    }
    else {
        const data = await login.json();
        localStorage.setItem('token', data.auth_token);
        localStorage.setItem('role', data.user.roles[0]);
        localStorage.setItem('username', data.user.username);
        const role = data.user.roles[0];
        if(role === 'company') {
          router.push('/company-profile-edit')
        }
        else if(role === 'student') {
          router.push('/student-profile-edit')
        }
        return;
    }
}
</script>