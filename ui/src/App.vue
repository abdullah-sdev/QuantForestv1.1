<template>
  <div id="app">
    <nav class="navbar">
      <h1>QuantForest</h1>
      <div class="nav-links">
        <router-link to="/">Dashboard</router-link>
        <router-link to="/strategy">Strategy</router-link>
        <router-link to="/backtest">Backtest</router-link>
      </div>
    </nav>
    <main class="container">
      <router-view />
    </main>
  </div>
</template>

<script setup>
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background: #f5f7fa;
  color: #333;
}

.navbar {
  background: #1a1a2e;
  color: white;
  padding: 1rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.nav-links a {
  color: #ccc;
  text-decoration: none;
  margin-left: 1.5rem;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  transition: all 0.2s;
}

.nav-links a:hover,
.nav-links a.router-link-active {
  background: #16213e;
  color: #00d9ff;
}

.container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 2rem;
}
</style>
