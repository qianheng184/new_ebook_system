import { defineStore } from 'pinia'
import { ref } from 'vue'
import { login, register, logout, getProfile } from '@/api/auth'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token') || '')
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))

  const isAuthenticated = ref(!!token.value)

  const setToken = (newToken) => {
    token.value = newToken
    localStorage.setItem('token', newToken)
    isAuthenticated.value = !!newToken
  }

  const setUser = (userData) => {
    user.value = userData
    localStorage.setItem('user', JSON.stringify(userData))
  }

  const loginUser = async (credentials) => {
    try {
      const response = await login(credentials)
      setToken(response.data.access)
      setUser(response.data.user)
      return response
    } catch (error) {
      throw error
    }
  }

  const registerUser = async (userData) => {
    try {
      const response = await register(userData)
      return response
    } catch (error) {
      throw error
    }
  }

  const logoutUser = async () => {
    try {
      await logout()
    } catch (error) {
      console.error('Logout error:', error)
    } finally {
      token.value = ''
      user.value = null
      isAuthenticated.value = false
      localStorage.removeItem('token')
      localStorage.removeItem('user')
    }
  }

  const fetchProfile = async () => {
    try {
      const response = await getProfile()
      setUser(response.data)
      return response
    } catch (error) {
      throw error
    }
  }

  return {
    token,
    user,
    isAuthenticated,
    loginUser,
    registerUser,
    logoutUser,
    fetchProfile
  }
})