import request from '@/utils/request'

export const sendMessage = (data) => {
  return request({
    url: '/ai/chat/',
    method: 'post',
    data
  })
}

export const getChatHistory = (sessionId) => {
  return request({
    url: '/ai/history/',
    method: 'get',
    params: { session_id: sessionId }
  })
}

export const getRecommendations = () => {
  return request({
    url: '/recommendations/hot/',
    method: 'get'
  })
}

export const getNewBooks = () => {
  return request({
    url: '/recommendations/new/',
    method: 'get'
  })
}

export const getRelatedBooks = (bookId) => {
  return request({
    url: '/recommendations/related/',
    method: 'get',
    params: { book_id: bookId }
  })
}
