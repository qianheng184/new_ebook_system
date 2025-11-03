<template>
  <div class="home">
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
      <!-- 英雄区 -->
      <section class="hero">
        <div class="hero-inner">
          <h2 class="hero-title">发现并开启你的下一本好书</h2>
          <p class="hero-subtitle">支持书名 / 作者 / ISBN 搜索</p>
          <div class="hero-search">
            <el-input
              v-model="searchKeyword"
              placeholder="搜索图书..."
              size="large"
              class="hero-input"
              @keyup.enter="handleSearch"
            >
              <template #append>
                <el-button type="primary" size="large" @click="handleSearch">
                  <el-icon><Search /></el-icon>
                  搜索图书
                </el-button>
              </template>
            </el-input>
          </div>
        </div>
      </section>

      <!-- 推荐书籍 -->
      <section class="section">
        <h2 class="section-title">热门推荐</h2>
        <div v-if="hotList.length > 0" class="books-grid">
          <div 
            v-for="book in hotList" 
            :key="book.id" 
            class="book-card"
            @click="goToBookDetail(book.id)"
          >
            <img :src="book.cover || defaultCover" :alt="book.title" class="book-cover" />
            <div class="book-info">
              <h3 class="book-title">{{ book.title }}</h3>
              <p class="book-author">{{ book.author }}</p>
              <p class="book-description">{{ book.description }}</p>
            </div>
          </div>
        </div>
        <el-empty v-else description="暂无推荐书籍" />
      </section>

      <section class="section">
        <h2 class="section-title">新书上市</h2>
        <div v-if="newList.length > 0" class="books-grid">
          <div 
            v-for="book in newList" 
            :key="book.id" 
            class="book-card"
            @click="goToBookDetail(book.id)"
          >
            <img :src="book.cover || defaultCover" :alt="book.title" class="book-cover" />
            <div class="book-info">
              <h3 class="book-title">{{ book.title }} <el-tag size="small" type="success">NEW</el-tag></h3>
              <p class="book-author">{{ book.author }}</p>
              <p class="book-description">{{ book.description }}</p>
            </div>
          </div>
        </div>
        <el-empty v-else description="暂无新书" />
      </section>

      <!-- 分类浏览 -->
      <section class="section">
        <h2 class="section-title">分类浏览</h2>
        <div class="categories">
          <el-tag 
            v-for="category in categories" 
            :key="category.id" 
            class="category-tag"
            @click="goToCategory(category.id)"
          >
            {{ category.name }}
          </el-tag>
        </div>
      </section>
    </el-main>

    <!-- Footer -->
    <footer class="site-footer">
      <div class="container footer-content">
        <div class="muted">© 智慧图书馆 · 提供便捷的图书查询与阅读体验</div>
        <div class="muted">联系邮箱：support@example.com</div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import defaultCover from '@/assets/placeholder-cover.svg'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useBooksStore } from '@/stores/books'
import { getHotRecommendations, getNewRecommendations } from '@/api/recommendations'

const router = useRouter()
const authStore = useAuthStore()
const booksStore = useBooksStore()

const searchKeyword = ref('')

const isAuthenticated = computed(() => authStore.isAuthenticated)
const user = computed(() => authStore.user)
const featuredBooks = computed(() => booksStore.books.slice(0, 6))
const hotList = ref([])
const newList = ref([])
const categories = computed(() => booksStore.categories)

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

const goToCategory = (categoryId) => {
  router.push({
    path: '/books',
    query: { category: categoryId }
  })
}

const handleLogout = async () => {
  await authStore.logoutUser()
  router.push('/')
}

onMounted(async () => {
  try {
    await booksStore.fetchCategories()
    hotList.value = await getHotRecommendations(6)
    newList.value = await getNewRecommendations(6)
  } catch {}
})
</script>

<style scoped>
.home {
  min-height: 100vh;
  background: #f8f9fa;
}

.header {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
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

/* 头部不再显示搜索框 */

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

/* 英雄区 */
.hero {
  background: linear-gradient(135deg, var(--color-primary) 0%, #6aa9ff 60%, #7a6bf7 100%);
  border-radius: 12px;
  padding: 48px 24px;
  margin-bottom: 24px;
  color: white;
}

.hero-inner {
  max-width: 860px;
  margin: 0 auto;
  text-align: center;
}

.hero-title {
  font-size: 32px;
  font-weight: 700;
  margin-bottom: 8px;
}

.hero-subtitle {
  opacity: 0.9;
  margin-bottom: 20px;
}

.hero-input {
  width: min(720px, 100%);
}

.section {
  margin: 40px 0;
}

.section-title {
  font-size: 24px;
  color: #2c3e50;
  margin-bottom: 20px;
}

.books-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 20px;
}

.book-card {
  background: white;
  border: 1px solid #eef0f3;
  border-radius: 12px;
  padding: 16px;
  cursor: pointer;
  box-shadow: var(--shadow-sm);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.book-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-md);
}

.book-cover {
  width: 100%;
  height: 200px;
  object-fit: cover;
  border-radius: 4px;
  margin-bottom: 12px;
}

.book-title {
  font-size: 16px;
  font-weight: bold;
  margin-bottom: 8px;
}

.book-author {
  color: #909399;
  font-size: 14px;
  margin-bottom: 8px;
}

.book-description {
  color: #606266;
  font-size: 12px;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.categories {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.category-tag {
  cursor: pointer;
  transition: transform 0.2s ease;
}

.category-tag:hover {
  transform: scale(1.05);
}

/* Footer */
.site-footer { margin-top: 30px; }
</style>
