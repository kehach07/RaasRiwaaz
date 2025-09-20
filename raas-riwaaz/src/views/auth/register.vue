<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-900">
    <div class="w-full max-w-md p-8 bg-gray-800 rounded-xl shadow-lg">
      <!-- Logo -->
      <div class="flex justify-center mb-2">
        <img src="@/assets/images/loginlogo.png" alt="Raas Riwaaz" class="w-66 h-auto" />
      </div>

      <!-- Title -->
      <h2 class="text-xl font-semibold text-center text-white mb-6" style="margin-bottom: 20px;">Register</h2>

      <!-- Register Form -->
      <form @submit.prevent="handleRegister" class="space-y-4">
        <!-- Name + Surname -->
        <div class="grid grid-cols-2 gap-4">
          <div class="relative">
            <span class="absolute inset-y-0 left-3 flex items-center text-gray-400">
              <i class="far fa-user"></i>
            </span>
            <input
              v-model="name"
              type="text"
              placeholder="Name"
              class="w-full pl-10 pr-4 py-3 text-white bg-transparent border border-orange-500 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500"
            />
          </div>

          <div class="relative">
            <span class="absolute inset-y-0 left-3 flex items-center text-gray-400">
              <i class="far fa-user"></i>
            </span>
            <input
              v-model="surname"
              type="text"
              placeholder="Surname"
              class="w-full pl-10 pr-4 py-3 text-white bg-transparent border border-orange-500 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500"
            />
          </div>
        </div>

        <!-- Email -->
        <div class="relative">
          <span class="absolute inset-y-0 left-3 flex items-center text-gray-400">
            <i class="far fa-envelope"></i>
          </span>
          <input
            v-model="email"
            type="email"
            placeholder="Email"
            class="w-full pl-10 pr-4 py-3 text-white bg-transparent border border-orange-500 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500"
          />
        </div>

        <!-- Password -->
        <div class="relative">
          <span class="absolute inset-y-0 left-3 flex items-center text-gray-400">
            <i class="far fa-lock"></i>
          </span>
          <input
            v-model="password"
            :type="showPassword ? 'text' : 'password'"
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

        <!-- Location + Budget -->
        <div class="grid grid-cols-2 gap-4">
          <div class="relative">
            <span class="absolute inset-y-0 left-3 flex items-center text-gray-400">
              <i class="fas fa-map-marker-alt"></i>
            </span>
            <input
              v-model="location"
              type="text"
              placeholder="Location"
              class="w-full pl-10 pr-4 py-3 text-white bg-transparent border border-orange-500 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500"
            />
          </div>

          <div class="relative">
            <span class="absolute inset-y-0 left-3 flex items-center text-gray-400">
              <i class="fas fa-wallet"></i>
            </span>
            <input
              v-model="total_budget"
              type="number"
              placeholder="Total Budget"
              class="w-full pl-10 pr-4 py-3 text-white bg-transparent border border-orange-500 rounded-lg focus:outline-none focus:ring-2 focus:ring-orange-500"
            />
          </div>
        </div>

        <!-- Register Button -->
        <button
          type="submit"
          class="w-full py-3 mt-4 bg-gradient-to-r from-red-500 to-orange-500 text-white font-semibold rounded-lg hover:from-orange-500 hover:to-red-500 transition-colors"
        >
          Register
        </button>
      </form>

      <!-- Already have an account -->
      <p class="mt-4 text-center text-gray-300">
        Already have an account?
        <router-link to="/" class="text-orange-500 hover:underline">Login</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth_store'

const auth = useAuthStore()
const showPassword = ref(false);
const name = ref('')
const password = ref('')
const location = ref('')
const total_budget = ref('')
const surname = ref('')
const email = ref('')
const handleRegister = () => {
  auth.register({
    name: name.value,
    password: password.value,
    location: location.value,
    total_budget: total_budget.value,
    surname: surname.value,
    email: email.value,
  })
}

</script>
