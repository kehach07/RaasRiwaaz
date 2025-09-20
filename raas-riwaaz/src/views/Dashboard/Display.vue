<template>
  <div class="min-h-screen bg-white text-white p-6">
    <!-- Header -->
    <div class="flex justify-between items-center mb-8">
      <h1 class="text-4xl md:text-5xl font-extrabold tracking-widest text-gold drop-shadow-lg">
        ✨ Raas Riwaaz Collection ✨
      </h1>

      <!-- Add New Dress Button -->
      <label
        for="fileInput"
        class="cursor-pointer bg-gold hover:bg-yellow-400 text-white font-bold px-5 py-3 rounded-full transition transform hover:scale-105"
      >
        + Add New Dress
      </label>
      <input
        id="fileInput"
        type="file"
        class="hidden"
        @change="handleFileChange"
      />
    </div>

    <!-- Grid -->
    <div class="grid grid-cols-4 md:grid-cols-4 gap-8">
  <div
    v-for="(dress, index) in display.imagelist"
    :key="index"
    class="relative overflow-hidden rounded-2xl shadow-lg bg-white"
  >
    <!-- Dress Image -->
    <img
  :src="`http://127.0.0.1:5000/${dress.photo_url}`"
  :alt="dress.name"
  class="w-full h-[300px] object-cover cursor-pointer"
   @click="openPurchaseModal(dress)"
/>
<div
  v-if="showPurchaseModal"
  class="fixed inset-0 bg-[#00000057] flex justify-center items-center z-50"
>
  <div class="bg-gray-900 text-white p-6 rounded-2xl shadow-2xl w-[450px]">
    <h2 class="text-2xl font-bold mb-4 text-gold">🛍 Purchase Dress</h2>

    <p class="text-lg font-semibold mb-2 text-orange-400">{{ selectedDress?.name }}</p>

    <input v-model="buyerName" placeholder="Client Name"
      class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-600" />

    <input v-model="buyerNumber" placeholder="Client Number"
      class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-600" />

    <input v-model="buyerLocation" placeholder="Client Location"
      class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-600" />

    <input type="date" v-model="purchaseDate"
      class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-600" />

    <input v-model="moneyPaid" type="number" placeholder="Money Paid"
      class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-600" />

    <select v-model="paymentMedium"
      class="w-full p-2 rounded mb-4 bg-gray-800 text-white border border-gray-600">
      <option value="cash">Cash</option>
      <option value="online">Online</option>
    </select>

    <div class="flex justify-end space-x-4 gap-2">
      <button @click="cancelPurchase"
        class="px-4 py-2 bg-gray-700 rounded hover:bg-gray-600">
        Cancel
      </button>
      <button @click="savePurchase"
        class="px-4 py-2 bg-gold text-black rounded font-bold hover:bg-yellow-400">
        Save
      </button>
    </div>
  </div>
</div>



    <!-- Dress Info -->
    <div class="text-center p-1">
        <div class="ml-63 mt-1 flex gap-1">
  <!-- Edit -->
  <font-awesome-icon
    :icon="['fas', 'edit']"
    class="cursor-pointer"
    style="color: #040a16;"
    @click="openEditModal(dress.id)"
  />
  <!-- Delete -->
  <font-awesome-icon
    :icon="['fas', 'trash']"
    class="cursor-pointer"
    style="color: #b91c1c;"
    @click="deleteDress(dress.id)"
  />
</div>
      <div class="text-xl font-semibold text-orange-600">{{ dress.name }}</div>
      <div class="text-black">Price With Jewellary: ₹{{ dress.price }}</div>
      <div class="text-black">Stock: {{ dress.stock }}</div>
    </div>
    
  </div>
</div>


    <!-- Name Input Modal -->
    <div
      v-if="showModal"
      class="fixed inset-0 bg-[#00000057] flex justify-center items-center"
    >
      <div class="bg-gray-900 p-6 rounded-xl shadow-xl w-96 text-black">
        <h2 class="text-xl font-bold mb-4 text-gold">Enter Dress Name</h2>
        <input
          v-model="newDressName"
          placeholder="Dress Name"
          class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-6004"
        />
        <h2 class="text-xl font-bold mb-4 text-gold">Enter Dress Stock</h2>
        <input
          v-model="stock"
          placeholder="Dress Name"
          class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-600"
        />
        <h2 class="text-xl font-bold mb-4 text-gold">Enter Per Piece price</h2>
        <input
          v-model="price"
          placeholder="Dress Name"
          class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-600"
        />
         <h2 class="text-xl font-bold mb-4 text-gold">Enter Cost Price</h2>
        <input
          v-model="costprice"
          placeholder="Dress Name"
          class="w-full p-2 rounded mb-3 bg-gray-800 text-white border border-gray-600"
        />
        <!-- <h2 class="text-xl font-bold mb-4">Enter Dress Name</h2>
        <input
          v-model="newDressName"
          placeholder="Dress Name"
          class="w-full border p-2 rounded mb-4"
        /> -->
        <div class="flex justify-end space-x-4 gap-2">
          <button @click="cancelUpload" class="px-4 py-2 bg-gray-300 rounded">
            Cancel
          </button>
          <button
  @click="saveDress"
  class="px-4 py-2 bg-gold rounded font-bold"
>
  {{ editMode ? "Update" : "Save" }}
</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref,onMounted } from "vue";
import axios from "axios";
import {useDisplayStore} from '@/stores/display_store';
const dresses = ref([]);
const selectedFile = ref(null);
const showModal = ref(false);
const newDressName = ref("");
const price = ref('');
const costprice = ref('');
const stock = ref('')
const editMode = ref(false);
const editDressId = ref(null);
const display = useDisplayStore();
// Handle file selection
const handleFileChange = (event) => {
  selectedFile.value = event.target.files[0];
  if (selectedFile.value) {
    editMode.value = false;
    showModal.value = true;
  }
};
const showPurchaseModal = ref(false);
const selectedDress = ref(null);

const buyerName = ref("");
const buyerNumber = ref("");
const buyerLocation = ref("");
const purchaseDate = ref(new Date().toISOString().split("T")[0]); // today
const moneyPaid = ref("");
const paymentMedium = ref("cash");

const openPurchaseModal = (dress) => {
  selectedDress.value = dress;
  showPurchaseModal.value = true;
};

const cancelPurchase = () => {
  buyerName.value = "";
  buyerNumber.value = "";
  buyerLocation.value = "";
  purchaseDate.value = new Date().toISOString().split("T")[0];
  moneyPaid.value = "";
  paymentMedium.value = "cash";
  showPurchaseModal.value = false;
};

const savePurchase = async () => {
  if (!buyerName.value || !buyerNumber.value || !moneyPaid.value) return;

  try {
    await axios.post("http://127.0.0.1:5000/api/purchases/add", {
      dress_id: selectedDress.value.id,
      buyer_name: buyerName.value,
      buyer_number: buyerNumber.value,
      buyer_location: buyerLocation.value,
      purchase_date: purchaseDate.value,
      money_paid: moneyPaid.value,
      payment_medium: paymentMedium.value,
    });

    cancelPurchase();
    alert("Purchase saved successfully!");
  } catch (err) {
    console.error("Purchase save failed", err);
  }
};
const openEditModal = async (dressId) => {
  try {
    const res = await axios.get(`http://127.0.0.1:5000/api/dresses/${dressId}`);
    const dress = res.data;

    editDressId.value = dress.id;
    newDressName.value = dress.name;
    price.value = dress.price;
    costprice.value = costprice.value;
    stock.value = dress.stock;
    selectedFile.value = null; // keep existing image unless replaced

    editMode.value = true;
    showModal.value = true;
  } catch (err) {
    console.error("Failed to fetch dress", err);
  }
};
const deleteDress = async (dressId) => {
  if (!confirm("Are you sure you want to delete this dress?")) return;

  try {
    await axios.delete(`http://127.0.0.1:5000/api/dresses/${dressId}`);
    alert("Dress deleted successfully!");
    await display.getAllDressImagesAction(); // refresh list
  } catch (err) {
    console.error("Failed to delete dress", err);
    alert("Error deleting dress!");
  }
};


// Cancel modal
const cancelUpload = () => {
  selectedFile.value = null;
  newDressName.value = "";
  price.value = "";
  costprice.value = "";
  stock.value = "";
  editMode.value = false;
  editDressId.value = null;
  showModal.value = false;
};
onMounted(async() => {
  await display.getAllDressImagesAction();
  
});
// Upload dress
const saveDress = async () => {
  if (!newDressName.value || !price.value || !stock.value || !costprice.value) return;

  const formData = new FormData();
  formData.append("name", newDressName.value);
  formData.append("price", price.value);
  formData.append("costprice",costprice.value)
  formData.append("stock", stock.value);
  if (selectedFile.value) {
    formData.append("image", selectedFile.value);
  }

  try {
    if (editMode.value) {
      await axios.put(
        `http://127.0.0.1:5000/api/dresses/${editDressId.value}`,
        formData,
        { headers: { "Content-Type": "multipart/form-data" } }
      );
    } else {
      await axios.post("http://127.0.0.1:5000/api/dresses/add", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
    }

    await display.getAllDressImagesAction();
    cancelUpload();
  } catch (err) {
    console.error("Save failed", err);
  }
};
</script>

<style scoped>
.text-gold {
  color: #d4af37;
}
.bg-gold {
  background-color: #d4af37;
}
</style>
