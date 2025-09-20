<template>
  <div class="p-6 bg-white rounded-lg shadow-md">
    <h2 class="text-2xl font-bold mb-4">📊 Business Summary</h2>

    <!-- Revenue vs Cost -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- Pie Chart -->
      <div class="chart-box">
        <h3 class="font-semibold mb-2">Revenue by Payment Medium</h3>
        <canvas id="pieChart"></canvas>
      </div>

      <!-- Bar Chart -->
      <div class="chart-box">
        <h3 class="font-semibold mb-2">Revenue by Dress</h3>
        <canvas id="barChart"></canvas>
      </div>
    </div>

    <!-- Totals -->
    <div class="mt-6 p-4 bg-gray-100 rounded-lg text-lg font-semibold">
      💰 Total Revenue: ₹{{ summary.total_revenue }} <br />
      💸 Total Cost: ₹{{ summary.total_cost }} <br />
      📈 Profit / Loss: 
      <span :class="summary.profit_loss >= 0 ? 'text-green-600' : 'text-red-600'">
        ₹{{ summary.profit_loss }}
      </span>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import { Chart, registerables } from "chart.js";

Chart.register(...registerables);

const summary = ref({
  total_revenue: 0,
  total_cost: 0,
  profit_loss: 0,
  revenue_by_medium: [],
  monthly_revenue: []
});

const fetchSummary = async () => {
  try {
    const res = await axios.get("http://127.0.0.1:5000/api/summary");
    summary.value = res.data;

    // Pie Chart
    new Chart(document.getElementById("pieChart"), {
      type: "pie",
      data: {
        labels: summary.value.revenue_by_medium.map(r => r.payment_medium),
        datasets: [{
          data: summary.value.revenue_by_medium.map(r => r.total),
          backgroundColor: ["#3b82f6", "#22c55e", "#f97316", "#e11d48"],
        }]
      },
      options: {
        plugins: {
          legend: { position: "bottom" }
        }
      }
    });

    // Bar Chart
    new Chart(document.getElementById("barChart"), {
      type: "bar",
      data: {
        labels: summary.value.monthly_revenue.map(m => m.month),
        datasets: [{
          label: "Revenue",
          data: summary.value.monthly_revenue.map(m => m.total),
          backgroundColor: "#3b82f6"
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: { y: { beginAtZero: true } }
      }
    });

  } catch (err) {
    console.error("Failed to fetch summary", err);
  }
};

onMounted(fetchSummary);
</script>

<style scoped>
.chart-box {
  background: #fff;
  border-radius: 10px;
  padding: 10px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
}

#pieChart {
  max-width: 250px;
  max-height: 250px;
  margin: auto;
}

#barChart {
  width: 100% !important;
  height: 300px !important;
}
</style>
