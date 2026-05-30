<script setup>
import { RouterView } from 'vue-router'
import Navbar from './components/Navbar.vue'
</script>

<template>
  <div class="container">

    <Navbar
      v-if="!['/login', '/register'].includes($route.path)"
    />

    <RouterView />

  </div>
</template>