<template>
  <div class="dashboard">
    <h2>Dashboard</h2>
    
    <div class="symbol-input">
      <input v-model="symbol" placeholder="Enter symbol (e.g., AAPL)" @keyup.enter="analyze" />
      <button @click="analyze">Analyze</button>
    </div>

    <div v-if="store.loading" class="loading">Loading...</div>

    <div v-if="store.error" class="error">{{ store.error }}</div>

    <div v-if="signal" class="signal-card" :class="signal.toLowerCase()">
      <h3>Current Signal</h3>
      <p class="signal-value">{{ signal }}</p>
    </div>

    <div v-if="store.modelTrained" class="model-status">
      <span class="trained">Model Trained</span>
    </div>

    <div v-if="metrics" class="metrics">
      <h3>Model Metrics</h3>
      <div class="metric-grid">
        <div class="metric">
          <span class="label">Train Accuracy</span>
          <span class="value">{{ (metrics.train_accuracy * 100).toFixed(1) }}%</span>
        </div>
        <div class="metric">
          <span class="label">Test Accuracy</span>
          <span class="value">{{ (metrics.test_accuracy * 100).toFixed(1) }}%</span>
        </div>
        <div class="metric">
          <span class="label">CV Mean</span>
          <span class="value">{{ (metrics.cv_mean * 100).toFixed(1) }}%</span>
        </div>
      </div>
    </div>

    <div v-if="riskLimits" class="risk-limits">
      <h3>Risk Limits</h3>
      <div class="metric-grid">
        <div class="metric">
          <span class="label">Max Position</span>
          <span class="value">{{ (riskLimits.max_position_size * 100).toFixed(0) }}%</span>
        </div>
        <div class="metric">
          <span class="label">Stop Loss</span>
          <span class="value">{{ (riskLimits.stop_loss * 100).toFixed(1) }}%</span>
        </div>
        <div class="metric">
          <span class="label">Take Profit</span>
          <span class="value">{{ (riskLimits.take_profit * 100).toFixed(1) }}%</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useApiStore } from '../stores/api'

const store = useApiStore()
const symbol = ref('AAPL')
const signal = ref(null)
const metrics = ref(null)
const riskLimits = ref(null)

async function analyze() {
  await store.fetchMarketData(symbol.value)
  const signalRes = await store.getSignal(symbol.value)
  signal.value = signalRes?.signal
  
  await store.getRiskLimits()
  riskLimits.value = store.riskLimits
}

onMounted(async () => {
  await store.getRiskLimits()
  riskLimits.value = store.riskLimits
})
</script>

<style scoped>
.dashboard {
  padding: 1rem 0;
}

.symbol-input {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
}

.symbol-input input {
  flex: 1;
  max-width: 300px;
  padding: 0.75rem 1rem;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 1rem;
}

.symbol-input button {
  padding: 0.75rem 2rem;
  background: #1a1a2e;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
}

.symbol-input button:hover {
  background: #16213e;
}

.signal-card {
  padding: 2rem;
  border-radius: 12px;
  margin-bottom: 2rem;
  text-align: center;
}

.signal-card.buy { background: #d4edda; color: #155724; }
.signal-card.sell { background: #f8d7da; color: #721c24; }
.signal-card.hold { background: #fff3cd; color: #856404; }

.signal-value {
  font-size: 2rem;
  font-weight: bold;
}

.metrics, .risk-limits {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  margin-bottom: 1.5rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.metric-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 1rem;
  margin-top: 1rem;
}

.metric {
  text-align: center;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
}

.metric .label {
  display: block;
  font-size: 0.85rem;
  color: #666;
  margin-bottom: 0.5rem;
}

.metric .value {
  font-size: 1.5rem;
  font-weight: bold;
  color: #1a1a2e;
}

.model-status {
  margin-bottom: 1.5rem;
}

.trained {
  background: #28a745;
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.85rem;
}

.error {
  color: #dc3545;
  padding: 1rem;
  background: #f8d7da;
  border-radius: 8px;
  margin-bottom: 1rem;
}

.loading {
  text-align: center;
  padding: 2rem;
  color: #666;
}
</style>
