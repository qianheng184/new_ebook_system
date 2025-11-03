<template>
  <div class="search-box">
    <el-input
      v-model="searchQuery"
      size="large"
      placeholder="搜索书名、作者、ISBN..."
      @keyup.enter="handleSearch"
    >
      <template #prefix>
        <el-icon><Search /></el-icon>
      </template>
      <template #append>
        <el-button type="primary" @click="handleSearch">
          搜索
        </el-button>
      </template>
    </el-input>
  </div>
</template>

<script setup>
import { ref, defineEmits } from 'vue'
import { Search } from '@element-plus/icons-vue'

const emit = defineEmits(['search'])

const searchQuery = ref('')

const handleSearch = () => {
  emit('search', searchQuery.value)
}
</script>

<style scoped lang="scss">
.search-box {
  width: 100%;
  max-width: 600px;
  margin: 0 auto;
}
</style>
