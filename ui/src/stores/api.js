import { defineStore } from 'pinia'
import axios from 'axios'

const API_URL = '/api'

export const useApiStore = defineStore('api', {
  state: () => ({
    marketData: null,
    features: null,
    modelTrained: false,
    trainingMetrics: null,
    prediction: null,
    signal: null,
    riskLimits: null,
    backtestResults: null,
    loading: false,
    error: null
  }),

  actions: {
    async fetchMarketData(symbol) {
      this.loading = true
      try {
        const res = await axios.get(`${API_URL}/data/${symbol}`)
        this.marketData = res.data
        return res.data
      } catch (e) {
        this.error = e.message
      } finally {
        this.loading = false
      }
    },

    async fetchFeatures(symbol) {
      try {
        const res = await axios.get(`${API_URL}/features/${symbol}`)
        this.features = res.data
        return res.data
      } catch (e) {
        this.error = e.message
      }
    },

    async trainModel(symbol) {
      this.loading = true
      try {
        const res = await axios.post(`${API_URL}/train`, { symbol })
        this.modelTrained = true
        this.trainingMetrics = res.data.metrics
        return res.data
      } catch (e) {
        this.error = e.message
      } finally {
        this.loading = false
      }
    },

    async getPrediction(symbol) {
      try {
        const res = await axios.get(`${API_URL}/predict/${symbol}`)
        this.prediction = res.data
        return res.data
      } catch (e) {
        this.error = e.message
      }
    },

    async getSignal(symbol, strategy = 'sma') {
      try {
        const endpoint = strategy === 'hybrid' ? `strategy/hybrid` : `strategy/sma`
        const res = await axios.get(`${API_URL}/${endpoint}/${symbol}`)
        this.signal = res.data
        return res.data
      } catch (e) {
        this.error = e.message
      }
    },

    async getRiskLimits() {
      try {
        const res = await axios.get(`${API_URL}/risk/limits`)
        this.riskLimits = res.data
        return res.data
      } catch (e) {
        this.error = e.message
      }
    },

    async runBacktest(symbol, capital = 100000) {
      this.loading = true
      try {
        const res = await axios.post(`${API_URL}/backtest`, { symbol, capital })
        this.backtestResults = res.data
        return res.data
      } catch (e) {
        this.error = e.message
      } finally {
        this.loading = false
      }
    }
  }
})
