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

// 响应拦截器 - 处理错误
apiClient.interceptors.response.use(
  response => response.data,
  error => {
    if (error.response?.status === 401) {
      // Token过期，跳转登录
      localStorage.removeItem('access_token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const getBooks = (params) => apiClient.get('/books/', { params })
export const getBookDetail = (id) => apiClient.get(`/books/${id}/`)
export const createBook = (data) => apiClient.post('/books/', data)
export const updateBook = (id, data) => apiClient.put(`/books/${id}/`, data)
export const deleteBook = (id) => apiClient.delete(`/books/${id}/`)
export const importBooks = (file) => {
  const formData = new FormData()
  formData.append('file', file)
  return apiClient.post('/books/import/', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}

export const importSample = () => apiClient.post('/books/import-sample/')
