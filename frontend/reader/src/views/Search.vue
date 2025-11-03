<template>
  <div class="search-page">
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
      <!-- 英雄区搜索 -->
      <section class="hero">
        <div class="hero-inner">
          <h2 class="hero-title">搜索图书</h2>
          <p class="hero-subtitle">输入书名、作者或关键词</p>
          <el-input
            v-model="searchKeyword"
            placeholder="请输入书名、作者或关键词..."
            size="large"
            class="hero-input"
            @keyup.enter="handleSearch"
          >
            <template #append>
              <el-button type="primary" size="large" @click="handleSearch">
                <el-icon><Search /></el-icon>
                搜索
              </el-button>
            </template>
          </el-input>
        </div>
      </section>

      <div class="layout">
        <!-- 侧边筛选 25% -->
        <aside class="filters">
          <h4>筛选条件</h4>
          <div class="filter-block">
            <div class="label">分类</div>
            <div class="category-tree">
              <div v-for="c in categories" :key="c.id" class="cat-node">
                <el-radio v-model="filters.category" :label="c.id">{{ c.name }}</el-radio>
                <div v-if="c.children && c.children.length" class="children">
                  <el-radio v-for="cc in c.children" :key="cc.id" v-model="filters.category" :label="cc.id">{{ cc.name }}</el-radio>
                </div>
              </div>
            </div>
          </div>
          <div class="filter-block">
            <div class="label">出版年份</div>
            <el-slider v-model="filters.year" range :min="1900" :max="new Date().getFullYear()" />
          </div>
          <div class="filter-block">
            <div class="label">馆藏状态</div>
            <el-radio-group v-model="filters.status">
              <el-radio-button label="">不限</el-radio-button>
              <el-radio-button label="available">可借阅</el-radio-button>
              <el-radio-button label="unavailable">已借出</el-radio-button>
            </el-radio-group>
          </div>
          <el-button type="primary" @click="handleSearch" :loading="loading" style="width:100%">应用筛选</el-button>
        </aside>

        <!-- 结果 75% -->
        <section class="results">
          <div class="toolbar">
            <div class="stats" v-if="searchResults.length">找到 {{ searchResults.length }} 本</div>
            <el-select v-model="filters.ordering" size="small" style="width: 180px" @change="handleSearch">
              <el-option label="相关度" value="-view_count" />
              <el-option label="出版时间(近→远)" value="-publish_year" />
              <el-option label="借阅热度" value="-borrow_count" />
            </el-select>
          </div>

          <div v-if="loading" class="loading"><el-skeleton :rows="6" animated /></div>

          <div v-else-if="searchResults.length > 0" class="results-grid">
            <div v-for="book in searchResults" :key="book.id" class="book-card" @click="goToBookDetail(book.id)">
              <div class="book-cover-container">
                <img :src="book.cover || defaultCover" :alt="book.title" class="book-cover" />
                <div class="book-overlay">
                  <el-button type="primary" size="small" @click.stop="startReading(book.id)">开始阅读</el-button>
                </div>
              </div>
              <div class="book-info">
                <h3 class="book-title">{{ book.title }}</h3>
                <p class="book-author">{{ book.author }}</p>
                <p class="book-description">{{ book.description }}</p>
                <div class="book-meta">
                  <span class="book-category">{{ book.category?.name }}</span>
                  <span class="stock" :class="book.status === 'available' ? 'ok' : 'no'">{{ book.status === 'available' ? '可借阅' : '已借出' }}</span>
                </div>
              </div>
            </div>
          </div>

          <div v-else-if="searchKeyword" class="no-results">
            <el-empty description="没有找到相关书籍" />
          </div>

          <div v-else class="search-tips">
            <div class="tips-content">
              <h3>搜索提示</h3>
              <div class="tips-grid">
                <div class="tip-item"><el-icon><Search /></el-icon><p>输入书名、作者名或关键词进行搜索</p></div>
                <div class="tip-item"><el-icon><Collection /></el-icon><p>支持模糊搜索，输入部分关键词即可</p></div>
                <div class="tip-item"><el-icon><Filter /></el-icon><p>左侧支持分类与状态筛选</p></div>
              </div>
            </div>
          </div>
        </section>
      </div>
    </el-main>

    <!-- Footer -->
    <footer class="site-footer">
      <div class="container footer-content">
        <div class="muted">© 智慧图书馆 · 强大的图书搜索与筛选</div>
        <div class="muted">联系邮箱：support@example.com</div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useBooksStore } from '@/stores/books'
import defaultCover from '@/assets/placeholder-cover.svg'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()
const booksStore = useBooksStore()

const searchKeyword = ref('')
const loading = ref(false)
const DEFAULT_YEAR_MIN = 1900
const DEFAULT_YEAR_MAX = new Date().getFullYear()
const filters = ref({ category: '', status: '', ordering: '-view_count', year: [DEFAULT_YEAR_MIN, DEFAULT_YEAR_MAX] })

const isAuthenticated = computed(() => authStore.isAuthenticated)
const user = computed(() => authStore.user)
const searchResults = computed(() => booksStore.searchResults)

const handleSearch = async () => {
  if (!searchKeyword.value.trim()) return
  
  loading.value = true
  try {
    const [ymin, ymax] = filters.value.year || []
    const params = {
      category: filters.value.category || undefined,
      status: filters.value.status || undefined,
      ordering: filters.value.ordering || undefined,
    }
    // 只有当用户调整了年份范围时才传递年份筛选，避免默认把 publish_year=0 的书过滤掉
    if (ymin !== DEFAULT_YEAR_MIN || ymax !== DEFAULT_YEAR_MAX) {
      params.year_min = ymin
      params.year_max = ymax
    }
    await booksStore.searchBooksByKeyword(searchKeyword.value, params)
  } catch (error) {
    console.error('搜索失败:', error)
  } finally {
    loading.value = false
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

const handleLogout = async () => {
  await authStore.logoutUser()
  router.push('/')
}

// 监听路由参数变化
watch(() => route.query.q, (newQuery) => {
  if (newQuery) {
    searchKeyword.value = newQuery
    handleSearch()
  }
})

onMounted(() => {
  if (route.query.q) {
    searchKeyword.value = route.query.q
    handleSearch()
  }
  booksStore.fetchCategories()
})
</script>

<style scoped>
.search-page { min-height: 100vh; background: #f8f9fa; }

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
.hero { background: linear-gradient(135deg, var(--color-primary) 0%, #6aa9ff 60%, #7a6bf7 100%); border-radius: 16px; padding: 36px 24px; margin-bottom: 24px; color: white; text-align: center; }
.hero-inner { max-width: 860px; margin: 0 auto; }
.hero-title { font-size: 28px; font-weight: 700; margin-bottom: 6px; }
.hero-subtitle { opacity: 0.9; margin-bottom: 16px; }
.hero-input { width: min(720px, 100%); margin: 0 auto 8px; }

.search-stats {
  color: #909399;
  font-size: 14px;
}

.search-results {
  background: white;
  border-radius: 8px;
  padding: 20px;
}

.layout { display:flex; gap:20px; }
.filters { width: 25%; background:#fff; border: 1px solid #eef0f3; border-radius:12px; padding:16px; height: fit-content; box-shadow: var(--shadow-sm); }
.filters h4 { margin:0 0 10px; }
.filter-block { margin-bottom:16px; }
.filter-block .label { color:#909399; font-size:13px; margin-bottom:6px; }
.category-tree .children { margin-left:16px; display:flex; flex-direction:column; gap:6px }
.results { flex:1; }
.toolbar { display:flex; justify-content:space-between; align-items:center; margin-bottom:12px }
.stock.ok { color:#52c41a }
.stock.no { color:#f5222d }

.loading {
  padding: 40px 0;
}

.results-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; }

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

.book-category {
  background: #ecf5ff;
  color: #409eff;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
}

.no-results {
  text-align: center;
  padding: 60px 0;
}

.suggestions {
  margin-top: 20px;
  text-align: left;
  max-width: 400px;
  margin: 20px auto 0;
}

.suggestions p {
  font-weight: bold;
  margin-bottom: 10px;
}

.suggestions ul {
  list-style: none;
  padding: 0;
}

.suggestions li {
  padding: 5px 0;
  color: #606266;
}

.search-tips {
  text-align: center;
  padding: 60px 0;
}

.tips-content h3 {
  font-size: 24px;
  color: #303133;
  margin-bottom: 30px;
}

.tips-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
  max-width: 800px;
  margin: 0 auto;
}

.tip-item {
  text-align: center;
  padding: 20px;
  border: 1px solid #e4e7ed;
  border-radius: 8px;
  transition: transform 0.3s;
}

.tip-item:hover {
  transform: translateY(-5px);
}

.tip-item .el-icon {
  font-size: 48px;
  color: #409eff;
  margin-bottom: 15px;
}

.tip-item p {
  color: #606266;
  line-height: 1.6;
}
</style>
