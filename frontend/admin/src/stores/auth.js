import { defineStore } from 'pinia'
import { ref } from 'vue'
import * as authAPI from '@/api/auth'

export const useAuthStore = defineStore('auth', () => {
  // 纠正历史遗留的 'undefined' 字符串
  const saved = localStorage.getItem('access_token')
  if (saved === 'undefined') {
    localStorage.removeItem('access_token')
  }
  const token = ref(saved && saved !== 'undefined' ? saved : null)
  const user = ref(null)
  const loading = ref(false)

  const isAuthenticated = ref(!!token.value)

  // 登录
  async function login(credentials) {
    loading.value = true
    try {
      const response = await authAPI.login(credentials)
      // 后端返回字段为 access_token / refresh_token
      token.value = response.access_token
      user.value = response.user
      isAuthenticated.value = true
      
      localStorage.setItem('access_token', response.access_token)
      localStorage.setItem('refresh_token', response.refresh_token)
      
      return response
    } finally {
      loading.value = false
    }
  }

  // 登出
  function logout() {
    token.value = null
    user.value = null
    isAuthenticated.value = false
    
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  }

  // 刷新token
  async function refreshToken() {
    try {
      const refreshToken = localStorage.getItem('refresh_token')
      if (!refreshToken) {
        throw new Error('No refresh token')
      }
      
      const response = await authAPI.refreshToken({ refresh: refreshToken })
      token.value = response.access
      // refresh 接口返回字段名为 access（simplejwt 默认）
      localStorage.setItem('access_token', response.access)
      
      return response
    } catch (error) {
      logout()
      throw error
    }
  }

  return {
    token,
    user,
    loading,
    isAuthenticated,
    login,
    logout,
    refreshToken
  }
})
