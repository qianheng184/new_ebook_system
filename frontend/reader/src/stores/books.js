import { defineStore } from 'pinia'
import { ref } from 'vue'
import { 
  getBooks, 
  getBookDetail, 
  searchBooks, 
  getCategories,
  getReadingProgress,
  updateReadingProgress
} from '@/api/books'

export const useBooksStore = defineStore('books', () => {
  const books = ref([])
  const currentBook = ref(null)
  const categories = ref([])
  const searchResults = ref([])
  const readingProgress = ref({})

  const fetchBooks = async (params = {}) => {
    try {
      const response = await getBooks(params)
      // 标准化：若为分页对象，取 results；否则直接用数组
      books.value = Array.isArray(response) ? response : (response?.results || [])
      return response
    } catch (error) {
      throw error
    }
  }

  const fetchBookDetail = async (bookId) => {
    try {
      const response = await getBookDetail(bookId)
      currentBook.value = response
      return response
    } catch (error) {
      throw error
    }
  }

  const searchBooksByKeyword = async (keyword, params = {}) => {
    try {
      const response = await searchBooks(keyword, params)
      searchResults.value = Array.isArray(response) ? response : (response?.results || [])
      return response
    } catch (error) {
      throw error
    }
  }

  const fetchCategories = async () => {
    try {
      const response = await getCategories()
      categories.value = Array.isArray(response) ? response : (response?.results || response || [])
      return response
    } catch (error) {
      throw error
    }
  }

  const fetchReadingProgress = async (bookId) => {
    try {
      const response = await getReadingProgress(bookId)
      readingProgress.value[bookId] = response
      return response
    } catch (error) {
      throw error
    }
  }

  const saveReadingProgress = async (bookId, progress) => {
    try {
      const response = await updateReadingProgress(bookId, progress)
      readingProgress.value[bookId] = response
      return response
    } catch (error) {
      throw error
    }
  }

  return {
    books,
    currentBook,
    categories,
    searchResults,
    readingProgress,
    fetchBooks,
    fetchBookDetail,
    searchBooksByKeyword,
    fetchCategories,
    fetchReadingProgress,
    saveReadingProgress
  }
})
