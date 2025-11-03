<template>
  <div class="book-detail-page">
    <!-- 顶部导航栏 -->
    <el-header class="header">
      <div class="header-content">
        <div class="logo">
          <h1>电子书阅读系统</h1>
        </div>
        <div class="nav">
          <div class="nav-links">
            <router-link to="/">首页</router-link>
            <router-link to="/books">书库</router-link>
            <router-link to="/ai">AI问答</router-link>
            <router-link v-if="!isAuthenticated" to="/login">登录</router-link>
            
            <el-dropdown v-if="isAuthenticated">
              <span class="user-info">
                <el-avatar :size="32" :src="user?.avatar" />
                {{ user?.username }}
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item @click="handleLogout">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
        </div>
      </div>
    </el-header>

    <!-- 主要内容 -->
    <el-main class="main-content">
      <div v-if="loading" class="loading">
        <el-skeleton :rows="10" animated />
      </div>
      
      <div v-else-if="book" class="book-detail">
        <!-- 书籍基本信息 -->
        <div class="book-header">
          <div class="book-cover-container">
            <img :src="book.cover || defaultCover" :alt="book.title" class="book-cover" />
          </div>
          <div class="book-info">
            <h1 class="book-title">{{ book.title }}</h1>
            <p class="book-author">作者：{{ book.author }}</p>
            <p class="book-meta-line">出版社：{{ book.publisher || '未知' }}</p>
            <p class="book-meta-line">出版年份：{{ book.publish_year || '未知' }}</p>
            <p class="book-meta-line">ISBN：{{ book.isbn }}</p>
            <div class="chips">
              <el-tag type="info" v-if="book.category?.name">{{ book.category?.name }}</el-tag>
              <el-tag :type="book.status==='available' ? 'success':'danger'">
                {{ book.status==='available' ? '可借阅' : '已借出' }}
              </el-tag>
            </div>

            <div class="action-buttons">
              <el-button type="primary" size="large" @click="startReading" class="read-btn">立即借阅/阅读</el-button>
              
            </div>

            <!-- 实时库存状态 -->
            <div class="stock-section">
              <div class="stock-line">
                <span>库存：</span>
                <el-tag size="small" :type="book.stock_available > 0 ? 'success' : 'danger'">
                  可借 {{ book.stock_available }} / 共 {{ book.stock_total }}
                </el-tag>
                <span class="stock-hint" v-if="isPolling">实时更新中…</span>
              </div>
              <el-progress
                :percentage="Math.min(100, Math.round((book.stock_available / Math.max(book.stock_total,1)) * 100))"
                :status="book.stock_available === 0 ? 'exception' : undefined"
                :stroke-width="10"
                class="stock-progress"
              />
            </div>
          </div>
        </div>

        <!-- 书籍描述 -->
        <div class="book-description">
          <h3>内容简介</h3>
          <p>{{ book.description }}</p>
        </div>

        <!-- 相关推荐 -->
        <div class="related-books">
          <h3>相关推荐</h3>
          <div class="books-grid">
            <div v-for="rb in relatedList" :key="rb.id" class="related-book-card" @click="goToBookDetail(rb.id)">
              <img :src="rb.cover || defaultCover" :alt="rb.title" class="related-book-cover" />
              <div class="related-book-info">
                <h4 class="related-book-title">{{ rb.title }}</h4>
                <p class="related-book-author">{{ rb.author }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <div v-else class="not-found">
        <el-empty description="书籍不存在" />
      </div>
    </el-main>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useBooksStore } from '@/stores/books'
import { getRelatedRecommendations } from '@/api/recommendations'
import defaultCover from '@/assets/placeholder-cover.svg'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()
const booksStore = useBooksStore()

const searchKeyword = ref('')
const loading = ref(false)
const isPolling = ref(false)
let pollTimer = null

const isAuthenticated = computed(() => authStore.isAuthenticated)
const user = computed(() => authStore.user)
const book = computed(() => booksStore.currentBook)
// 阅读进度功能已隐藏
const relatedList = ref([])

const fetchBookDetail = async () => {
  loading.value = true
  try {
    await booksStore.fetchBookDetail(route.params.id)
    // 阅读进度功能已隐藏
  } catch (error) {
    console.error('获取书籍详情失败:', error)
  } finally {
    loading.value = false
  }
}

const startReading = () => {
  if (!isAuthenticated.value) {
    router.push('/login')
    return
  }
  router.push(`/reader/${route.params.id}`)
}

// 实时库存轮询（每5秒刷新一次）
const startStockPolling = () => {
  stopStockPolling()
  isPolling.value = true
  pollTimer = setInterval(async () => {
    try {
      const res = await booksStore.fetchBookDetail(route.params.id)
      // currentBook 已在 store 中更新
    } catch (e) {
      // 忽略瞬时失败，连续失败可考虑停止
    }
  }, 5000)
}

const stopStockPolling = () => {
  if (pollTimer) {
    clearInterval(pollTimer)
    pollTimer = null
  }
  isPolling.value = false
}

const handleSearch = () => {
  if (searchKeyword.value.trim()) {
    router.push({
      path: '/search',
      query: { q: searchKeyword.value }
    })
  }
}

const goToBookDetail = (bookId) => {
  router.push(`/book/${bookId}`)
}

const handleLogout = async () => {
  await authStore.logoutUser()
  router.push('/')
}

const formatDate = (dateString) => {
  if (!dateString) return '未知'
  return new Date(dateString).toLocaleDateString('zh-CN')
}

onMounted(() => {
  fetchBookDetail()
})

// 监听路由参数变化
watch(() => route.params.id, async () => {
  await fetchBookDetail()
  startStockPolling()
  try {
    const res = await getRelatedRecommendations({ book_id: route.params.id })
    relatedList.value = res
  } catch {}
})

// 加载相关推荐
onMounted(async () => {
  try {
    const res = await getRelatedRecommendations({ book_id: route.params.id })
    relatedList.value = res
  } catch {}
  // 初始加载详情并开始轮询
  await fetchBookDetail()
  startStockPolling()
})

onUnmounted(() => {
  stopStockPolling()
})
</script>

<style scoped>
.book-detail-page {
  min-height: 100vh;
  background: #f5f7fa;
}

.header {
  background: white;
  border-bottom: 1px solid #e4e7ed;
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
}

.logo h1 {
  color: #409eff;
  margin: 0;
}

.nav {
  display: flex;
  align-items: center;
  gap: 20px;
}

.search-input {
  width: 300px;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 20px;
}

.nav-links a {
  text-decoration: none;
  color: #606266;
  transition: color 0.3s;
}

.nav-links a:hover {
  color: #409eff;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.main-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.loading {
  background: white;
  border-radius: 8px;
  padding: 40px;
}

.book-detail {
  background: white;
  border-radius: 8px;
  padding: 30px;
}

.book-header {
  display: flex;
  gap: 30px;
  margin-bottom: 40px;
}

.book-cover-container {
  flex-shrink: 0;
}

.book-cover {
  width: 250px;
  height: 350px;
  object-fit: cover;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.book-info {
  flex: 1;
}

.book-title {
  font-size: 28px;
  color: #303133;
  margin-bottom: 16px;
}

.book-author,
.book-category,
.book-pages,
.book-publish-date {
  font-size: 16px;
  color: #606266;
  margin-bottom: 12px;
}

.book-meta-line {
  font-size: 16px;
  color: #606266;
  margin-bottom: 8px;
}

.book-rating {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}

.rating-count {
  color: #909399;
  font-size: 14px;
}

.action-buttons {
  margin-top: 30px;
  display: flex;
  gap: 20px;
}

.chips {
  display: flex;
  gap: 10px;
  align-items: center;
  margin-top: 8px;
}

.read-btn {
  min-width: 120px;
}

.stock-section {
  margin-top: 20px;
}

.stock-line {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
  color: #606266;
}

.stock-hint {
  color: #909399;
  font-size: 12px;
}

.stock-progress {
  max-width: 420px;
}

.book-description {
  margin-bottom: 40px;
}

.book-description h3,
.book-toc h3,
.related-books h3 {
  font-size: 20px;
  color: #303133;
  margin-bottom: 16px;
  border-left: 4px solid #409eff;
  padding-left: 12px;
}

.book-description p {
  line-height: 1.8;
  color: #606266;
  font-size: 15px;
}

.book-toc {
  margin-bottom: 40px;
}

.toc-content {
  border: 1px solid #e4e7ed;
  border-radius: 8px;
  padding: 20px;
}

.chapter-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 0;
  border-bottom: 1px solid #f0f0f0;
}

.chapter-item:last-child {
  border-bottom: none;
}

.chapter-title {
  color: #606266;
}

.chapter-page {
  color: #909399;
  font-size: 14px;
}

.more-chapters {
  text-align: center;
  color: #909399;
  margin-top: 10px;
}

.related-books {
  margin-bottom: 20px;
}

.books-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.related-book-card {
  border: 1px solid #e4e7ed;
  border-radius: 8px;
  padding: 16px;
  cursor: pointer;
  transition: transform 0.3s, box-shadow 0.3s;
}

.related-book-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.related-book-cover {
  width: 100%;
  height: 120px;
  object-fit: cover;
  border-radius: 4px;
  margin-bottom: 12px;
}

.related-book-title {
  font-size: 14px;
  font-weight: bold;
  margin-bottom: 8px;
  color: #303133;
}

.related-book-author {
  font-size: 12px;
  color: #909399;
}

.not-found {
  background: white;
  border-radius: 8px;
  padding: 60px 0;
}
</style>
