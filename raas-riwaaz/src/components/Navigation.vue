<template>
  <div>
    <!-- Navbar -->
    <header
      class="flex items-center justify-between 
             bg-gradient-to-r from-orange-700 via-yellow-600 to-orange-600 
             text-white px-6 py-2 shadow-lg"
    >
      <!-- Left: Logo -->
      <div class="flex items-center">
        <img
          src="@/assets/images/raas_riwaaz-077.png"
          alt="Logo"
          class="h-16 w-44"
        />
      </div>

      <!-- Center: Navigation Links -->
      <nav class="flex space-x-8 text-base font-semibold">
        <RouterLink to="/display" class="hover:text-orange-300 transition duration-200 text-white">Display</RouterLink>
        <RouterLink to="/clientdata" class="hover:text-orange-300 transition duration-200 text-white">Client Data</RouterLink>
        <RouterLink to="/expense" class="hover:text-orange-300 transition duration-200 text-white">Expenses</RouterLink>
        <RouterLink to="/summary" class="hover:text-orange-300 transition duration-200 text-white">Summary</RouterLink>
        <RouterLink to="/" class="hover:text-orange-300 transition duration-200 text-white">Logout</RouterLink>
      </nav>

      <!-- Right: Admin Name + Calculator -->
      <div class="flex items-center space-x-3">
        <span
          class="bg-white/10 backdrop-blur-md px-3 py-1.5 
                 rounded-full shadow-md text-sm font-medium 
                 border border-white/20"
        >
          {{ adminName }}
        </span>

        <!-- Calculator Icon -->
        <font-awesome-icon
          :icon="['fas', 'calculator']"
          class="cursor-pointer text-white text-xl hover:text-orange-300"
          @click="toggleCalculator"
        />
      </div>
    </header>

    <!-- Calculator Popup (Side Panel) -->
    <div
      v-if="showCalculator"
      class="fixed right-0 top-0 h-full w-80 bg-gray-900 text-white shadow-2xl z-50 p-4"
    >
      <div class="flex justify-between items-center mb-4">
        <h2 class="text-lg font-bold">🧮 Calculator</h2>
        <button @click="toggleCalculator" class="text-red-400 hover:text-red-600">✖</button>
      </div>

      <!-- Display -->
      <div class="bg-gray-800 p-3 rounded mb-4 text-right text-2xl font-mono">
        {{ currentInput || "0" }}
      </div>

      <!-- Buttons -->
      <div class="grid grid-cols-4 gap-2">
        <button v-for="btn in buttons" :key="btn" @click="handleClick(btn)"
          class="bg-gray-700 hover:bg-gray-600 p-3 rounded text-lg font-bold">
          {{ btn }}
        </button>
      </div>
    </div>
  </div>
</template>
<script setup lang="ts">
import { ref, onMounted } from "vue"
import { useAuthStore } from '@/stores/auth_store'

const auth = useAuthStore()
const adminName = ref("")

// Calculator state
const showCalculator = ref(false)
const currentInput = ref("")
const buttons = [
  "7","8","9","/",
  "4","5","6","*",
  "1","2","3","-",
  "0",".","=","+",
  "C"
]

const toggleCalculator = () => {
  showCalculator.value = !showCalculator.value
}

const handleClick = (btn: string) => {
  if (btn === "C") {
    currentInput.value = ""
  } else if (btn === "=") {
    try {
      currentInput.value = eval(currentInput.value).toString()
    } catch {
      currentInput.value = "Error"
    }
  } else {
    currentInput.value += btn
  }
}

onMounted(() => {
  adminName.value = auth.user?.username || ""
})
</script>
