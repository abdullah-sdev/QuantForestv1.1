<template>
  <div class="backtest">
    <h2>Backtest</h2>

    <div class="controls">
      <div class="control-group">
        <label>Symbol</label>
        <input v-model="symbol" placeholder="e.g., AAPL" />
      </div>
      <div class="control-group">
        <label>Initial Capital ($)</label>
        <input v-model.number="capital" type="number" />
      </div>
      <button @click="runBacktest" :disabled="store.loading">
        {{ store.loading ? 'Running...' : 'Run Backtest' }}
      </button>
    </div>

    <div v-if="results" class="results">
      <div class="summary">
        <div class="summary-item">
          <span class="label">Initial Capital</span>
          <span class="value">${{ results.initial_capital.toLocaleString() }}</span>
        </div>
        <div class="summary-item">
          <span class="label">Final Capital</span>
          <span class="value" :class="{ positive: results.returns > 0, negative: results.returns < 0 }">
            ${{ results.final_capital.toLocaleString() }}
          </span>
        </div>
        <div class="summary-item">
          <span class="label">Total Return</span>
          <span class="value" :class="{ positive: results.returns > 0, negative: results.returns < 0 }">
            {{ (results.returns * 100).toFixed(2) }}%
          </span>
        </div>
        <div class="summary-item">
          <span class="label">Number of Trades</span>
          <span class="value">{{ results.num_trades }}</span>
        </div>
      </div>

      <div v-if="results.trades?.length" class="trades">
        <h3>Trade History</h3>
        <table>
          <thead>
            <tr>
              <th>Type</th>
              <th>Price</th>
              <th>Index</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(trade, i) in results.trades" :key="i">
              <td :class="trade.type.toLowerCase()">{{ trade.type }}</td>
              <td>${{ trade.price.toFixed(2) }}</td>
              <td>{{ trade.index }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useApiStore } from '../stores/api'

const store = useApiStore()
const symbol = ref('AAPL')
const capital = ref(100000)
const results = ref(null)

async function runBacktest() {
  results.value = await store.runBacktest(symbol.value, capital.value)
}
</script>

<style scoped>
.backtest {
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

.control-group input {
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

.results {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.summary {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.summary-item {
  text-align: center;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
}

.summary-item .label {
  display: block;
  font-size: 0.85rem;
  color: #666;
  margin-bottom: 0.5rem;
}

.summary-item .value {
  font-size: 1.5rem;
  font-weight: bold;
}

.positive { color: #28a745; }
.negative { color: #dc3545; }

.trades h3 {
  margin-bottom: 1rem;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  padding: 0.75rem;
  text-align: left;
  border-bottom: 1px solid #eee;
}

th {
  background: #f8f9fa;
  font-weight: 600;
}

.buy { color: #28a745; font-weight: bold; }
.sell { color: #dc3545; font-weight: bold; }
</style>
