<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-900">
    <div class="w-full max-w-sm p-8 bg-gray-800 rounded-xl shadow-lg">
      <!-- Logo -->
      <div class="flex justify-center mb-2">
        <img src="@/assets/images/loginlogo.png" alt="Raas Riwaaz" class="w-72 h-auto" />
      </div>

      <!-- Title -->
      <h2 class="text-lg font-semibold text-center text-white mb-10" style="margin-bottom: 20px;">Admin Login</h2>

      <!-- Login Form -->
     <form @submit.prevent="handleLogin" class="space-y-4">
  <!-- Email -->
  <div>
    <label class="sr-only" for="email">UserName</label>
    <div class="relative">
      <span class="absolute inset-y-0 left-3 flex items-center text-gray-400">
        <i class="far fa-envelope"></i>
      </span>
      <input
        v-model="name"
        type="name"
        id="name"
        placeholder="User Name"
        class="w-full pl-10 pr-4 py-3 text-white bg-transparent border border-orange-500 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500"
      />
    </div>
  </div>

  <!-- Password -->
  <div>
    <label class="sr-only" for="password">Password</label>
    <div class="relative">
      <span class="absolute inset-y-0 left-3 flex items-center text-gray-400">
        <i class="far fa-lock"></i>
      </span>
      <input
        v-model="password"
        :type="showPassword ? 'text' : 'password'"
        id="password"
        placeholder="Password"
        class="w-full pl-10 pr-10 py-3 text-white bg-transparent border border-orange-500 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500"
      />
      <button
        type="button"
        class="absolute inset-y-0 right-3 flex items-center text-gray-500"
        @click="showPassword = !showPassword"
      >
        <i :class="showPassword ? 'far fa-eye-slash' : 'far fa-eye'"></i>
      </button>
    </div>
  </div>

  <!-- Login button -->
  <button
    type="submit"
    class="w-full py-3 mt-4 bg-gradient-to-r from-red-500 to-orange-500 text-white font-semibold rounded-lg hover:from-orange-500 hover:to-red-500 transition-colors"
  >
    Login
  </button>
</form>

      <!-- Register link -->
      <p class="mt-4 text-center text-gray-300">
  Don't have an account?
  <router-link
    to="/register"
    class="mt-4 text-center text-white"
  >
    Register
  </router-link>
</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import register from '@/views/auth/register.vue'
import { useAuthStore } from '@/stores/auth_store'

const auth = useAuthStore()
import { useRouter } from "vue-router"
const router = useRouter()
const name = ref("");
const password = ref("");
const rememberMe = ref(false);
const showPassword = ref(false);

const handleLogin = () => {
  auth.login(name.value, password.value)
}

</script>

<style>
/* Optional: Adjust input icons if using fontawesome */
</style>
