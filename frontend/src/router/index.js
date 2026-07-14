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
    },
    {
      path: '/student-profile-edit',
      name: 'student_profile_edit',
      component: () => import('../views/StudentProfile.vue')
    },
    {
      path: '/drive/:id/applications',
      name: 'drive_applications',
      component: () => import('../views/ApplicationView.vue')
    },
    {
      path: '/student/profile/:id',
      name: 'student_profile_view',
      component: () => import('../views/StudentView.vue')
    },
    {
      path: '/admin/drives',
      name: 'admin_drives_view',
      component: () => import('../views/AdminDrive.vue')
    },
    {
      path: '/admin/statistics',
      name: 'admin_stats_view',
      component: () => import('../views/Stats.vue')
    }
  ],
})

export default router
