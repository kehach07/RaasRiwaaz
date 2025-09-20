<script setup lang="ts">
import { RouterLink, RouterView } from 'vue-router'
import { onMounted, ref } from 'vue';
import Navigation from './components/Navigation.vue'
// import UserNavigation from './components/UserNavigation.vue';
import Login from '..\views\auth\loginpage.vue'
import { useAuthStore } from './stores/auth_store';
const auth = useAuthStore();
// import HelloWorld from './components/HelloWorld.vue'
const visible = ref(false);
onMounted(() => {
  visible.value = false;
  auth.initializeFromLocalStorage()

  console.log("auth.roleforfindyourspot",auth.roleforfindyourspot)
});
</script>

<template>
  
  <Navigation v-if="($route.path !== '/' && $route.path !== '/register')" />
    <router-view />
</template>

<style scoped>

</style>
