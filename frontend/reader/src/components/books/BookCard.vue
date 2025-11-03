<template>
  <div class="book-card" @click="handleClick">
    <div class="book-cover">
      <img v-if="book.cover" :src="book.cover" :alt="book.title" />
      <div v-else class="cover-placeholder">
        <span>{{ book.title.substring(0, 2) }}</span>
      </div>
    </div>
    
    <div class="book-info">
      <h3 class="book-title">{{ book.title }}</h3>
      <p class="book-author">{{ book.author }}</p>
      
      <div class="book-meta">
        <span v-if="book.category" class="category-tag">
          {{ book.category.name }}
        </span>
        <span
          class="status-badge"
          :class="book.status === 'available' ? 'available' : 'unavailable'"
        >
          {{ book.status === 'available' ? '可借阅' : '已借出' }}
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { defineProps, defineEmits } from 'vue'

const props = defineProps({
  book: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['click'])

const handleClick = () => {
  emit('click', props.book)
}
</script>

<style scoped lang="scss">
.book-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 1rem;
  cursor: pointer;
  transition: all 0.3s;
  background: white;
  
  &:hover {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    transform: translateY(-4px);
  }
  
  .book-cover {
    width: 100%;
    height: 200px;
    margin-bottom: 1rem;
    border-radius: 4px;
    overflow: hidden;
    
    img {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }
    
    .cover-placeholder {
      width: 100%;
      height: 100%;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      display: flex;
      align-items: center;
      justify-content: center;
      
      span {
        font-size: 48px;
        color: white;
        font-weight: bold;
      }
    }
  }
  
  .book-info {
    .book-title {
      font-size: 16px;
      font-weight: 600;
      margin: 0 0 0.5rem 0;
      color: #212529;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    
    .book-author {
      font-size: 14px;
      color: #6c757d;
      margin: 0 0 0.75rem 0;
    }
    
    .book-meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 0.5rem;
      
      .category-tag {
        font-size: 12px;
        padding: 4px 8px;
        background: #f8f9fa;
        border-radius: 4px;
        color: #6c757d;
      }
      
      .status-badge {
        font-size: 12px;
        padding: 4px 8px;
        border-radius: 4px;
        
        &.available {
          background: #d4edda;
          color: #155724;
        }
        
        &.unavailable {
          background: #f8d7da;
          color: #721c24;
        }
      }
    }
  }
}
</style>
