import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'load',
      component: () => import('../views/Login.vue')
    },
    {
      path: '/login',
      name: 'login',
      component: () => import('../views/Login.vue'),
    },
    {
      path: '/register',
      name: 'register',
      component: () => import('../views/Register.vue'),
    },
    {
      path: '/admin-dashboard',
      name: 'admin_dashboard',
      component: () => import('../views/AdminDashboard.vue'),
    },
    {
      path: '/company-dashboard',
      name: 'company_dashboard',
      component: () => import('../views/CompanyDashboard.vue')
    },
    {
      path: '/company-profile-edit',
      name: 'company_profile_edit',
      component: () => import('../views/CompanyProfile.vue')
    },
    {
      path: '/create-drive',
      name: 'create_drive',
      component: () => import('../views/CreateDrive.vue')
    },
    {
      path: '/student-dashboard',
      name: 'student_dashboard',
      component: () => import('../views/StudentDashboard.vue')
    },
    {
      path: '/drive/:id',
      name: 'drive_view',
      component: () => import('../views/JobView.vue')
    }
  ],
})

export default router
