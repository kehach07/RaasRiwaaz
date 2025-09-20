<template>
  <div class="p-6">
    <!-- Header -->
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-2xl font-bold text-orange-700">Expenses</h1>
      <button
        @click="openAddModal"
        class="bg-orange-600 hover:bg-orange-700 text-white px-4 py-2 rounded-lg shadow-md"
      >
        + Add Expense
      </button>
    </div>

    <!-- Expenses Grid -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
      <div
        v-for="exp in expenses"
        :key="exp.id"
        class="relative overflow-hidden rounded-2xl shadow-lg bg-white"
      >
        <img
          v-if="exp.photo_url"
          :src="`${apiBase}/${exp.photo_url}`"
          alt="Expense Photo"
          class="w-full h-[200px] object-cover cursor-pointer"
        />
        <div class="p-2 ml-2">
          <div class="font-bold text-lg text-gray-800">{{ exp.material_name }}</div>
          <div class="text-sm text-gray-600">Category: {{ exp.category }}</div>
          <div class="text-sm text-gray-600">Date: {{ exp.expense_date }}</div>
          <div class="text-orange-700 font-bold mt-2">₹ {{ exp.amount }}</div>

          <div class="flex justify-end gap-2 mt-1">
            <button
              @click="openEditModal(exp)"
              class="px-3 py-1 bg-yellow-500 hover:bg-yellow-600 text-white text-sm rounded"
            >
              Edit
            </button>
            <button
              @click="deleteExpense(exp.id)"
              class="px-3 py-1 bg-red-600 hover:bg-red-700 text-white text-sm rounded"
            >
              Delete
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Total Summary -->
    <div class="mt-6 p-4 bg-gray-100 rounded-lg shadow">
      <h2 class="text-lg font-bold text-gray-800">
        Total Cost: ₹ {{ total }}
      </h2>
    </div>

    <!-- Add/Edit Modal -->
    <div
      v-if="showModal"
      class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-50"
    >
      <div class="bg-white p-6 rounded-lg w-96 shadow-lg">
        <h2 class="text-xl font-bold mb-4">
          {{ isEdit ? "Edit Expense" : "Add Expense" }}
        </h2>

        <form @submit.prevent="isEdit ? updateExpense() : addExpense()">
          <div class="mb-3">
            <label class="block text-sm font-medium text-gray-700">Category</label>
            <input
              v-model="form.category"
              type="text"
              class="w-full border rounded px-3 py-2 mt-1"
              required
            />
          </div>

          <div class="mb-3">
            <label class="block text-sm font-medium text-gray-700">Material Name</label>
            <input
              v-model="form.material_name"
              type="text"
              class="w-full border rounded px-3 py-2 mt-1"
              required
            />
          </div>

          <div class="mb-3">
            <label class="block text-sm font-medium text-gray-700">Amount</label>
            <input
              v-model="form.amount"
              type="number"
              class="w-full border rounded px-3 py-2 mt-1"
              required
            />
          </div>

          <div class="mb-3">
            <label class="block text-sm font-medium text-gray-700">Photo</label>
            <input type="file" @change="handleFileUpload" class="mt-1" />
          </div>

          <div class="flex justify-end gap-2 mt-4">
            <button
              type="button"
              @click="closeModal"
              class="px-4 py-2 bg-gray-300 hover:bg-gray-400 rounded"
            >
              Cancel
            </button>
            <button
              type="submit"
              class="px-4 py-2 bg-orange-600 hover:bg-orange-700 text-white rounded"
            >
              {{ isEdit ? "Update" : "Save" }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue"
import axios from "axios"

const apiBase = "http://localhost:5000" // 🔗 Flask API Base URL

const expenses = ref([])
const total = ref(0)
const showModal = ref(false)
const isEdit = ref(false)
const currentId = ref(null)

const form = ref({
  category: "",
  material_name: "",
  amount: "",
  photo: null,
})

// 📌 Fetch all expenses
const fetchExpenses = async () => {
  const res = await axios.get(`${apiBase}/api/expenses`)
  expenses.value = res.data.expenses
  total.value = res.data.total
}

// 📌 Handle File Upload
const handleFileUpload = (e) => {
  form.value.photo = e.target.files[0]
}

// 📌 Add Expense
const addExpense = async () => {
  const fd = new FormData()
  fd.append("category", form.value.category)
  fd.append("material_name", form.value.material_name)
  fd.append("amount", form.value.amount)
  if (form.value.photo) fd.append("photo", form.value.photo)

  await axios.post(`${apiBase}/api/expenses`, fd)
  closeModal()
  fetchExpenses()
}

// 📌 Open Edit Modal
const openEditModal = (exp) => {
  isEdit.value = true
  currentId.value = exp.id
  form.value.category = exp.category
  form.value.material_name = exp.material_name
  form.value.amount = exp.amount
  form.value.photo = null
  showModal.value = true
}

// 📌 Update Expense
const updateExpense = async () => {
  const fd = new FormData()
  fd.append("category", form.value.category)
  fd.append("material_name", form.value.material_name)
  fd.append("amount", form.value.amount)
  if (form.value.photo) fd.append("photo", form.value.photo)

  await axios.put(`${apiBase}/api/expenses/${currentId.value}`, fd)
  closeModal()
  fetchExpenses()
}

// 📌 Delete Expense
const deleteExpense = async (id) => {
  if (!confirm("Are you sure you want to delete this expense?")) return
  await axios.delete(`${apiBase}/api/expenses/${id}`)
  fetchExpenses()
}

// 📌 Modal Controls
const openAddModal = () => {
  isEdit.value = false
  form.value = { category: "", material_name: "", amount: "", photo: null }
  showModal.value = true
}
const closeModal = () => {
  showModal.value = false
}

onMounted(() => {
  fetchExpenses()
})
</script>
