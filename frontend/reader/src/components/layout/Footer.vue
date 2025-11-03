<template>
  <footer class="footer">
    <div class="container">
      <div class="footer-content">
        <div class="footer-section">
          <h3>关于我们</h3>
          <p>智慧图书馆管理系统</p>
        </div>
        
        <div class="footer-section">
          <h3>联系方式</h3>
          <p v-if="config.contact_phone">电话：{{ config.contact_phone }}</p>
          <p v-if="config.contact_email">邮箱：{{ config.contact_email }}</p>
          <p v-if="config.address">地址：{{ config.address }}</p>
        </div>
        
        <div class="footer-section">
          <h3>开放时间</h3>
          <p>{{ config.opening_hours || '周一至周日 8:00-20:00' }}</p>
        </div>
      </div>
      
      <div class="footer-bottom">
        <p>© 2025 智慧图书馆. All rights reserved.</p>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const config = ref({
  contact_phone: '',
  contact_email: '',
  address: '',
  opening_hours: ''
})

onMounted(() => {
  // 可以从API获取图书馆配置
  // fetchConfig()
})
</script>

<style scoped lang="scss">
.footer {
  background-color: #212529;
  color: #ffffff;
  padding: 3rem 0 1rem;
  margin-top: 4rem;
  
  .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
  }
  
  .footer-content {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 2rem;
    margin-bottom: 2rem;
    
    .footer-section {
      h3 {
        font-size: 18px;
        margin-bottom: 1rem;
        color: #43a047;
      }
      
      p {
        margin: 0.5rem 0;
        color: #6c757d;
        font-size: 14px;
      }
    }
  }
  
  .footer-bottom {
    border-top: 1px solid #6c757d;
    padding-top: 1rem;
    text-align: center;
    
    p {
      margin: 0;
      color: #6c757d;
      font-size: 14px;
    }
  }
}

@media (max-width: 768px) {
  .footer-content {
    grid-template-columns: 1fr !important;
  }
}
</style>
