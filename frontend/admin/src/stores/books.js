import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import * as booksAPI from '@/api/books'

export const useBooksStore = defineStore('books', () => {
  // State
  const books = ref([])
  const total = ref(0)
  const loading = ref(false)
  const currentBook = ref(null)
  const filters = ref({
    search: '',
    category: null,
    status: '',
    ordering: '-created_at'
  })
  const pagination = ref({
    page: 1,
    page_size: 20
  })

  // Getters
  const availableBooks = computed(() => 
    books.value.filter(book => book.status === 'available')
  )

  // Actions
  async function fetchBooks() {
    loading.value = true
    try {
      const params = { ...filters.value, ...pagination.value }
      const response = await booksAPI.getBooks(params)
      books.value = response.results
      total.value = response.count
    } finally {
      loading.value = false
    }
  }

  async function fetchBookDetail(id) {
    loading.value = true
    try {
      currentBook.value = await booksAPI.getBookDetail(id)
    } finally {
      loading.value = false
    }
  }

  async function createBook(data) {
    const book = await booksAPI.createBook(data)
    books.value.unshift(book)
    total.value++
    return book
  }

  async function updateBook(id, data) {
    const book = await booksAPI.updateBook(id, data)
    const index = books.value.findIndex(b => b.id === id)
    if (index !== -1) books.value[index] = book
    return book
  }

  async function deleteBook(id) {
    await booksAPI.deleteBook(id)
    books.value = books.value.filter(b => b.id !== id)
    total.value--
  }

  async function importBooks(file) {
    loading.value = true
    try {
      const response = await booksAPI.importBooks(file)
      await fetchBooks() // 重新获取图书列表
      return response
    } finally {
      loading.value = false
    }
  }

  async function importSample() {
    loading.value = true
    try {
      const response = await booksAPI.importSample()
      await fetchBooks()
      return response
    } finally {
      loading.value = false
    }
  }

  return {
    books,
    total,
    loading,
    currentBook,
    filters,
    pagination,
    availableBooks,
    fetchBooks,
    fetchBookDetail,
    createBook,
    updateBook,
    deleteBook,
    importBooks,
    importSample
  }
})
