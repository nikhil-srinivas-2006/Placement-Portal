<script setup>
import {ref} from 'vue'
const name = ref('Rohit Kumar')
const url = '@/assets/logo.svg'
const isAuth = ref(true)
function changeName() {
  name.value = "Name changed"
}
</script>

<template>
<div>
  <h1> Welcome to my Vue App! </h1>
  <p> This is a simple Vue.js application </p>
  <p> Hello {{name}} </p>
  <img :src="url" alt="Vue Logo" width="100" height="100" />
</div>
<div v-if="isAuth">
  <p> You have been verified {{name}} </p>
  <input type="button" value="Change" v-on:click="changeName" />
</div>
<div v-else>
  <p> You are not authorised to view this page </p>
</div>

</template>

<style scoped>

</style>
