import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器 - 添加Token
apiClient.interceptors.request.use(config => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export const getDashboardStats = () => apiClient.get('/dashboard/stats/')
export const getTrends = (days = 7) => apiClient.get(`/dashboard/trends/?days=${days}`)
export const getHotBooks = (limit = 10) => apiClient.get(`/dashboard/hot-books/?limit=${limit}`)
export const getCategoryDistribution = () => apiClient.get('/dashboard/category-distribution/')
