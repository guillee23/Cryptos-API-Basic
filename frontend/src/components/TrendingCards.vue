<script setup>
import { ref, onMounted } from "vue"
import api from "../services/api"

const trending = ref([])
const loading = ref(false)
const error = ref("")

async function getTrending() {
  loading.value = true
  error.value = ""

  try {
    const response = await api.get("/api/trending")
    trending.value = response.data
  } catch {
    error.value = "Error cargando criptos trending"
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  getTrending()
})
</script>

<template>
  <div style="margin-top:40px;">
    <h2>Top 3 Trending</h2>

    <p v-if="loading">Cargando...</p>
    <p v-if="error" style="color:red;">{{ error }}</p>

    <div
      style="
        display: flex;
        gap: 20px;
        justify-content: center;
        margin-top: 20px;
        flex-wrap: wrap;
      "
    >
      <div
        v-for="coin in trending"
        :key="coin"
        style="
          background: #1e1e1e;
          color: white;
          padding: 20px;
          width: 200px;
          border-radius: 12px;
          box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        "
      >
        <h3>{{ coin }}</h3>
      </div>
    </div>
  </div>
</template>
