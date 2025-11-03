<template>
  <div class="books-page">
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
      <section class="hero">
        <div class="hero-inner">
          <h2 class="hero-title">探索书库</h2>
          <p class="hero-subtitle">按分类浏览，或直接搜索你想看的书</p>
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
      <!-- 筛选条件 -->
      <div class="filters">
        <el-select v-model="selectedCategory" placeholder="选择分类" clearable>
          <el-option
            v-for="category in categories"
            :key="category.id"
            :label="category.name"
            :value="category.id"
          />
        </el-select>
        
        <el-select v-model="sortBy" placeholder="排序方式">
          <el-option label="最新" value="newest" />
          <el-option label="热门" value="popular" />
          <el-option label="评分" value="rating" />
        </el-select>
      </div>

      <!-- 书籍列表 -->
      <div class="books-container">
        <div v-if="loading" class="loading">
          <el-skeleton :rows="6" animated />
        </div>
        
        <div v-else-if="books && books.length" class="books-grid">
          <div 
            v-for="book in books" 
            :key="book.id" 
            class="book-card"
            @click="goToBookDetail(book.id)"
          >
            <div class="book-cover-container">
              <img :src="book.cover || defaultCover" :alt="book.title" class="book-cover" />
              <div class="book-overlay">
                <el-button type="primary" size="small" @click.stop="startReading(book.id)">
                  开始阅读
                </el-button>
              </div>
            </div>
            <div class="book-info">
              <h3 class="book-title">{{ book.title }}</h3>
              <p class="book-author">{{ book.author }}</p>
              <p class="book-description">{{ book.description }}</p>
              <div class="book-meta">
                <span class="book-category">{{ book.category?.name }}</span>
                <span class="book-rating">
                  <el-rate
                    v-model="book.rating"
                    disabled
                    show-score
                    text-color="#ff9900"
                    score-template="{value}"
                  />
                </span>
              </div>
            </div>
          </div>
        </div>
        <el-empty v-else description="没有找到书籍" />

        <!-- 分页 -->
        <div class="pagination">
          <el-pagination
            v-model:current-page="currentPage"
            v-model:page-size="pageSize"
            :page-sizes="[12, 24, 36, 48]"
            :total="total"
            layout="total, sizes, prev, pager, next, jumper"
            @size-change="handleSizeChange"
            @current-change="handleCurrentChange"
          />
        </div>
      </div>
    </el-main>

    <!-- Footer -->
    <footer class="site-footer">
      <div class="container footer-content">
        <div class="muted">© 智慧图书馆 · 探索你的下一本好书</div>
        <div class="muted">联系邮箱：support@example.com</div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useBooksStore } from '@/stores/books'
import defaultCover from '@/assets/placeholder-cover.svg'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()
const booksStore = useBooksStore()

const searchKeyword = ref('')
const selectedCategory = ref('')
const sortBy = ref('newest')
const currentPage = ref(1)
const pageSize = ref(12)
const total = ref(0)
const loading = ref(false)

const isAuthenticated = computed(() => authStore.isAuthenticated)
const user = computed(() => authStore.user)
const books = computed(() => booksStore.books)
const categories = computed(() => booksStore.categories)

const fetchBooks = async () => {
  loading.value = true
  try {
    const params = {
      page: currentPage.value,
      page_size: pageSize.value,
      category: selectedCategory.value,
      sort: sortBy.value
    }
    
    if (route.query.category) {
      params.category = route.query.category
      selectedCategory.value = route.query.category
    }
    
    await booksStore.fetchBooks(params)
    total.value = booksStore.books.length
  } catch (error) {
    console.error('获取书籍列表失败:', error)
  } finally {
    loading.value = false
  }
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

const startReading = (bookId) => {
  if (!isAuthenticated.value) {
    router.push('/login')
    return
  }
  router.push(`/reader/${bookId}`)
}

const handleSizeChange = (newSize) => {
  pageSize.value = newSize
  currentPage.value = 1
  fetchBooks()
}

const handleCurrentChange = (newPage) => {
  currentPage.value = newPage
  fetchBooks()
}

const handleLogout = async () => {
  await authStore.logoutUser()
  router.push('/')
}

// 监听筛选条件变化
watch([selectedCategory, sortBy], () => {
  currentPage.value = 1
  fetchBooks()
})

onMounted(async () => {
  await booksStore.fetchCategories()
  fetchBooks()
})
</script>

<style scoped>
.books-page {
  min-height: 100vh;
  background: #f8f9fa;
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

/* 英雄区 */
.hero { background: linear-gradient(135deg, var(--color-primary) 0%, #6aa9ff 60%, #7a6bf7 100%); border-radius: 16px; padding: 36px 24px; margin-bottom: 24px; color: white; }
.hero-inner { max-width: 860px; margin: 0 auto; text-align: center; }
.hero-title { font-size: 28px; font-weight: 700; margin-bottom: 6px; }
.hero-subtitle { opacity: 0.9; margin-bottom: 16px; }
.hero-input { width: min(720px, 100%); }

.filters {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
}

.books-container { background: #fff; border: 1px solid #eef0f3; border-radius: 12px; padding: 20px; box-shadow: var(--shadow-sm); }

.loading {
  padding: 40px 0;
}

.books-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; margin-bottom: 20px; }

.book-card { border: 1px solid #e4e7ed; border-radius: 12px; overflow: hidden; cursor: pointer; box-shadow: var(--shadow-sm); transition: transform 0.25s ease, box-shadow 0.25s ease; }

.book-card:hover { transform: translateY(-4px); box-shadow: var(--shadow-md); }

.book-cover-container {
  position: relative;
  height: 200px;
  overflow: hidden;
}

.book-cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.book-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s;
}

.book-card:hover .book-overlay {
  opacity: 1;
}

.book-info {
  padding: 16px;
}

.book-title {
  font-size: 16px;
  font-weight: bold;
  margin-bottom: 8px;
  color: #303133;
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
  margin-bottom: 12px;
}

.book-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.book-category { background: #e9f4ff; color: var(--color-primary); padding: 2px 8px; border-radius: 4px; font-size: 12px; }

.pagination {
  display: flex;
  justify-content: center;
  margin-top: 20px;
}
</style>
