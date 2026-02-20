<script setup>
import ConnectionCheck from "./components/ConnectionCheck.vue"
import CryptoSearch from "./components/CryptoSearch.vue"
import TrendingCards from "./components/TrendingCards.vue"
</script>

<template>
  <div style="text-align:center; margin-top:50px;">
    <h1>API CRYPTOS</h1>
    
    <ConnectionCheck />
    <hr style="margin:23px 0;">
    <TrendingCards />
    <hr style="margin:23px 0;">
    <CryptoSearch />
  </div>
</template>
