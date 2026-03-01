import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from './views/Dashboard.vue'
import Backtest from './views/Backtest.vue'
import Strategy from './views/Strategy.vue'

const routes = [
  { path: '/', name: 'Dashboard', component: Dashboard },
  { path: '/backtest', name: 'Backtest', component: Backtest },
  { path: '/strategy', name: 'Strategy', component: Strategy }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
