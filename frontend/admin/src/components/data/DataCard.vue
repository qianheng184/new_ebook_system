<template>
  <el-card class="data-card">
    <template #header>
      <div class="card-header">
        <el-icon :size="24" :color="iconColor">
          <component :is="icon" />
        </el-icon>
        <span class="title">{{ title }}</span>
      </div>
    </template>
    <div class="card-body">
      <div class="value">{{ value }}</div>
      <div class="description" v-if="description">{{ description }}</div>
    </div>
  </el-card>
</template>

<script setup>
import { defineProps } from 'vue'

const props = defineProps({
  title: {
    type: String,
    required: true
  },
  value: {
    type: [String, Number],
    required: true
  },
  icon: {
    type: String,
    default: 'DataLine'
  },
  iconColor: {
    type: String,
    default: '#1890ff'
  },
  description: {
    type: String,
    default: ''
  }
})
</script>

<style scoped lang="scss">
.data-card {
  .card-header {
    display: flex;
    align-items: center;
    gap: 8px;
    
    .title {
      font-size: 14px;
      color: #00000073;
    }
  }
  
  .card-body {
    .value {
      font-size: 30px;
      font-weight: bold;
      color: #000000e0;
      margin-bottom: 8px;
    }
    
    .description {
      font-size: 12px;
      color: #00000073;
    }
  }
}
</style>
