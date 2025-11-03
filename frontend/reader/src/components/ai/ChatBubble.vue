<template>
  <div class="chat-bubble" :class="type">
    <div class="bubble-content">
      <div class="message">{{ message }}</div>
      <div class="timestamp">{{ formattedTime }}</div>
    </div>
  </div>
</template>

<script setup>
import { computed, defineProps } from 'vue'

const props = defineProps({
  type: {
    type: String,
    required: true,
    validator: (value) => ['user', 'ai'].includes(value)
  },
  message: {
    type: String,
    required: true
  },
  timestamp: {
    type: String,
    default: () => new Date().toISOString()
  }
})

const formattedTime = computed(() => {
  const date = new Date(props.timestamp)
  return date.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
})
</script>

<style scoped lang="scss">
.chat-bubble {
  display: flex;
  margin-bottom: 1rem;
  
  &.user {
    justify-content: flex-end;
    
    .bubble-content {
      background: #1e88e5;
      color: white;
    }
  }
  
  &.ai {
    justify-content: flex-start;
    
    .bubble-content {
      background: #f5f5f5;
      color: #212529;
    }
  }
  
  .bubble-content {
    max-width: 70%;
    padding: 0.75rem 1rem;
    border-radius: 12px;
    
    .message {
      font-size: 14px;
      line-height: 1.5;
      word-wrap: break-word;
    }
    
    .timestamp {
      font-size: 12px;
      margin-top: 0.25rem;
      opacity: 0.7;
    }
  }
}
</style>
