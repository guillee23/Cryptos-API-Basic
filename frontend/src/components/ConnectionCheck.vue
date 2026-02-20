<script setup>
import { ref } from "vue"
import api from "../services/api"

const message = ref("")

async function checkConnection() {
  message.value = ""
  try {
    const response = await api.get("/api/connection")
    message.value = response.data.message
  } catch {
    message.value = "Error conectando con el backend"
  }
}
</script>

<template>
  <div>
    <h2>Comprobar conexión</h2>
    <button @click="checkConnection">Verificar backend</button>
    <p v-if="message" style="margin-top:10px; color:green;">
      {{ message }}
    </p>
  </div>
</template>
