import request from '@/utils/request'

export const getBooks = (params) => {
  return request({
    url: '/books/',
    method: 'get',
    params
  })
}

export const getBookDetail = (id) => {
  return request({
    url: `/books/${id}/`,
    method: 'get'
  })
}

export const searchBooks = (keyword, params = {}) => {
  return request({
    url: '/books/search/',
    method: 'get',
    params: {
      q: keyword,
      ...params
    }
  })
}

export const getCategories = () => {
  return request({
    url: '/books/categories/',
    method: 'get'
  })
}

export const getReadingProgress = (bookId) => {
  return request({
    url: `/reading/progress/${bookId}/`,
    method: 'get'
  })
}

export const updateReadingProgress = (bookId, data) => {
  return request({
    url: `/reading/progress/${bookId}/`,
    method: 'post',
    data
  })
}