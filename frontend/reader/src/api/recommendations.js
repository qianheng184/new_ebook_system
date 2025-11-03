import request from '@/utils/request'

export const getHotRecommendations = (limit = 6) => {
  return request({ url: `/recommendations/hot/?limit=${limit}`, method: 'get' })
}

export const getNewRecommendations = (limit = 6) => {
  return request({ url: `/recommendations/new/?limit=${limit}`, method: 'get' })
}

export const getRelatedRecommendations = (params) => {
  return request({ url: `/recommendations/related/`, method: 'get', params })
}
