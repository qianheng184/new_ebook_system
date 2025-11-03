import { defineStore } from 'pinia'
import { ref } from 'vue'
import * as aiAPI from '@/api/ai'
import { v4 as uuidv4 } from 'uuid'

export const useAiStore = defineStore('ai', () => {
  // State
  const messages = ref([])
  const loading = ref(false)
  const sessionId = ref('')
  
  // 初始化会话ID
  const initSession = () => {
    if (!sessionId.value) {
      sessionId.value = uuidv4()
    }
  }
  
  // 发送消息
  const sendMessage = async (question) => {
    initSession()
    
    // 添加用户消息
    messages.value.push({
      type: 'user',
      message: question,
      timestamp: new Date().toISOString()
    })
    
    loading.value = true
    
    try {
      const response = await aiAPI.sendMessage({
        question,
        session_id: sessionId.value
      })
      
      // 添加AI回复
      messages.value.push({
        type: 'ai',
        message: response.answer,
        relatedBooks: response.related_books || [],
        timestamp: new Date().toISOString()
      })
      
      return response
    } catch (error) {
      // 添加错误消息
      messages.value.push({
        type: 'ai',
        message: '抱歉，出现了一些问题，请稍后再试。',
        timestamp: new Date().toISOString()
      })
      throw error
    } finally {
      loading.value = false
    }
  }
  
  // 清空对话历史
  const clearMessages = () => {
    messages.value = []
    sessionId.value = ''
  }
  
  return {
    messages,
    loading,
    sessionId,
    sendMessage,
    clearMessages
  }
})
