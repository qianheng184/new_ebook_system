<template>
  <header class="header">
    <div class="container">
      <div class="logo">
        <h1>📚 智慧图书馆</h1>
      </div>
      
      <nav class="nav">
        <router-link to="/">首页</router-link>
        <router-link to="/search">图书查询</router-link>
        <router-link to="/books">图书列表</router-link>
        <router-link to="/ai-assistant">AI问答</router-link>
      </nav>
    </div>
  </header>
</template>

<script setup>
</script>

<style scoped lang="scss">
.header {
  background: linear-gradient(135deg, #1e88e5 0%, #1565c0 100%);
  color: white;
  padding: 1rem 0;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  
  .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  
  .logo h1 {
    margin: 0;
    font-size: 24px;
    font-weight: 600;
  }
  
  .nav {
    display: flex;
    gap: 2rem;
    
    a {
      color: white;
      text-decoration: none;
      font-size: 16px;
      transition: opacity 0.3s;
      
      &:hover {
        opacity: 0.8;
      }
      
      &.router-link-active {
        font-weight: bold;
        border-bottom: 2px solid white;
      }
    }
  }
}
</style>
