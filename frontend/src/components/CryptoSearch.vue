<script setup>
import { ref } from "vue"
import api from "../services/api"

const crypto = ref("")
const result = ref(null)
const error = ref("")
const loading = ref(false)

async function getCrypto() {
  loading.value = true
  result.value = null
  error.value = ""

  try {
    const response = await api.get("/api/crypto", {
      params: { coin: crypto.value }
    })

    if (response.data.error) {
      error.value = response.data.error
    } else {
      result.value = response.data
    }

  } catch {
    error.value = "Error consultando el backend"
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div style="margin-top:40px;">
    <h2>Consultar criptomoneda</h2>

    <input v-model="crypto" placeholder="bitcoin, ethereum..." />
    <button @click="getCrypto" :disabled="loading">
      {{ loading ? "Consultando..." : "Consultar" }}
    </button>

    <div v-if="result" style="margin-top:20px;">
      <h3>{{ result.coin }}</h3>
      <p>EUR: {{ result.eur }} €</p>
      <p>USD: {{ result.usd }} $</p>
    </div>

    <p v-if="error" style="margin-top:20px; color:red;">
      {{ error }}
    </p>
  </div>
</template>
