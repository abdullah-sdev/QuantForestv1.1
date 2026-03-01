<template>
  <div class="strategy">
    <h2>Trading Strategies</h2>

    <div class="controls">
      <div class="control-group">
        <label>Symbol</label>
        <input v-model="symbol" placeholder="e.g., AAPL" />
      </div>
      <div class="control-group">
        <label>Strategy</label>
        <select v-model="strategy">
          <option value="sma">SMA Crossover</option>
          <option value="hybrid">Hybrid (ML + Indicators)</option>
        </select>
      </div>
      <button @click="runStrategy" :disabled="store.loading">
        {{ store.loading ? 'Running...' : 'Run Strategy' }}
      </button>
    </div>

    <div v-if="result" class="result-card">
      <div class="result-header">
        <h3>{{ result.strategy }}</h3>
        <span class="signal" :class="result.signal.toLowerCase()">{{ result.signal }}</span>
      </div>
      <p class="symbol-name">{{ result.symbol }}</p>
    </div>

    <div v-if="store.error" class="error">{{ store.error }}</div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useApiStore } from '../stores/api'

const store = useApiStore()
const symbol = ref('AAPL')
const strategy = ref('sma')
const result = ref(null)

async function runStrategy() {
  result.value = await store.getSignal(symbol.value, strategy.value)
}
</script>

<style scoped>
.strategy {
  padding: 1rem 0;
}

.controls {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
  align-items: flex-end;
}

.control-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.control-group label {
  font-size: 0.85rem;
  color: #666;
}

.control-group input,
.control-group select {
  padding: 0.75rem 1rem;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 1rem;
  min-width: 200px;
}

.controls button {
  padding: 0.75rem 2rem;
  background: #1a1a2e;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
}

.controls button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.result-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.signal {
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-weight: bold;
}

.signal.buy { background: #d4edda; color: #155724; }
.signal.sell { background: #f8d7da; color: #721c24; }
.signal.hold { background: #fff3cd; color: #856404; }

.symbol-name {
  font-size: 1.5rem;
  color: #666;
}

.error {
  color: #dc3545;
  padding: 1rem;
  background: #f8d7da;
  border-radius: 8px;
  margin-top: 1rem;
}
</style>
