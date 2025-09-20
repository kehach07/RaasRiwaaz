<template>
  <div class="min-h-screen bg-white text-gray-900 p-8">
    <h1 class="text-3xl font-bold text-gray-800 mb-6">🧾 Client Purchases</h1>

    <!-- Filters -->
    <div class="flex gap-4 mb-6">
      <input
        v-model="filters.name"
        placeholder="Filter by Client Name"
        class="p-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-400 focus:outline-none w-64"
        @input="fetchPurchases"
      />
      <input
        v-model="filters.dress"
        placeholder="Filter by Dress Name"
        class="p-2 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-400 focus:outline-none w-64"
        @input="fetchPurchases"
      />
    </div>

    <!-- Purchases Table -->
    <div class="overflow-x-auto bg-white rounded-lg shadow-md">
      <table class="w-full border-collapse">
        <thead class="bg-gray-100 text-gray-700 text-sm uppercase">
          <tr>
            <th class="p-3 text-left">Client Name</th>
            <th class="p-3 text-left">Number</th>
            <th class="p-3 text-left">Location</th>
            <th class="p-3 text-left">Dress</th>
            <th class="p-3 text-left">Date</th>
            <th class="p-3 text-left">Paid</th>
            <th class="p-3 text-left">Payment</th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="purchase in purchases"
            :key="purchase.purchase_id"
            class="border-b hover:bg-gray-50 transition"
          >
            <td class="p-3">{{ purchase.buyer_name }}</td>
            <td class="p-3">{{ purchase.buyer_number }}</td>
            <td class="p-3">{{ purchase.buyer_location }}</td>
            <td class="p-3 font-semibold text-blue-600">{{ purchase.dress_name }}</td>
            <td class="p-3">{{ purchase.purchase_date }}</td>
            <td class="p-3 font-medium text-green-600">₹{{ purchase.money_paid }}</td>
            <td class="p-3">{{ purchase.payment_medium }}</td>
          </tr>
          <tr v-if="purchases.length === 0">
            <td colspan="7" class="p-4 text-center text-gray-500">
              No purchases found
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const purchases = ref([]);
const filters = ref({ name: "", dress: "" });

const fetchPurchases = async () => {
  try {
    const res = await axios.get("http://127.0.0.1:5000/api/purchases", {
      params: {
        name: filters.value.name,
        dress: filters.value.dress,
      },
    });
    purchases.value = res.data;
  } catch (err) {
    console.error("Failed to fetch purchases", err);
  }
};

onMounted(fetchPurchases);
</script>
