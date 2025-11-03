<template>
  <div class="reader-page">
    <!-- 阅读器顶部工具栏 -->
    <div class="reader-toolbar">
      <div class="toolbar-left">
        <el-button @click="goBack" type="primary" text>
          <el-icon><ArrowLeft /></el-icon>
          返回
        </el-button>
        <span class="book-title">{{ book?.title }}</span>
      </div>
      
      <div class="toolbar-center">
        <el-button-group>
          <el-button @click="prevPage" :disabled="currentPage <= 1">
            <el-icon><ArrowLeft /></el-icon>
            上一页
          </el-button>
          <el-button @click="nextPage" :disabled="currentPage >= totalPages">
            下一页
            <el-icon><ArrowRight /></el-icon>
          </el-button>
        </el-button-group>
        
        <div class="page-info">
          <span>{{ currentPage }} / {{ totalPages }}</span>
        </div>
      </div>
      
      <div class="toolbar-right">
        <el-button-group>
          <el-button @click="zoomOut" :disabled="fontSize <= 14">
            <el-icon><Minus /></el-icon>
          </el-button>
          <el-button @click="zoomIn" :disabled="fontSize >= 24">
            <el-icon><Plus /></el-icon>
          </el-button>
        </el-button-group>
        
        <el-select v-model="theme" size="small" style="width: 100px;">
          <el-option label="白天" value="light" />
          <el-option label="夜间" value="dark" />
          <el-option label="护眼" value="eye-care" />
        </el-select>
        
        <el-button @click="toggleFullscreen" type="primary" text>
          <el-icon v-if="!isFullscreen"><FullScreen /></el-icon>
          <el-icon v-else><Close /></el-icon>
        </el-button>
      </div>
    </div>

    <!-- 阅读器内容区域 -->
    <div 
      class="reader-content" 
      :class="[theme, { 'fullscreen': isFullscreen }]"
      @click="toggleToolbar"
    >
      <div class="content-wrapper" :style="{ fontSize: fontSize + 'px' }">
        <div v-if="loading" class="loading-content">
          <el-skeleton :rows="10" animated />
        </div>
        
        <div v-else-if="bookContent" class="book-content">
          <div class="page-content">
            <h2 class="chapter-title">{{ currentChapter?.title || '正文' }}</h2>
            <div class="text-content" v-html="bookContent"></div>
          </div>
        </div>
        
        <div v-else class="no-content">
          <el-empty description="书籍内容加载中..." />
        </div>
      </div>
    </div>

    <!-- 阅读器底部工具栏 -->
    <div v-show="showToolbar" class="reader-footer">
      <div class="progress-container">
        <el-slider
          v-model="currentPage"
          :min="1"
          :max="totalPages"
          :show-tooltip="false"
          @change="handlePageChange"
        />
        <div class="progress-info">
          <span>阅读进度：{{ progressPercentage }}%</span>
          <span>第 {{ currentPage }} 页 / 共 {{ totalPages }} 页</span>
        </div>
      </div>
      
      <div class="footer-actions">
        <el-button @click="addBookmark" type="primary" size="small">
          <el-icon><Star /></el-icon>
          添加书签
        </el-button>
        <el-button @click="showToc" type="success" size="small">
          <el-icon><List /></el-icon>
          目录
        </el-button>
      </div>
    </div>

    <!-- 目录抽屉 -->
    <el-drawer
      v-model="showTocDrawer"
      title="目录"
      direction="ltr"
      size="300px"
    >
      <div class="toc-list">
        <div
          v-for="chapter in book?.toc"
          :key="chapter.id"
          class="toc-item"
          :class="{ 'active': chapter.page === currentPage }"
          @click="jumpToPage(chapter.page)"
        >
          <span class="chapter-title">{{ chapter.title }}</span>
          <span class="chapter-page">第 {{ chapter.page }} 页</span>
        </div>
      </div>
    </el-drawer>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, watch, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useBooksStore } from '@/stores/books'

const route = useRoute()
const router = useRouter()
const booksStore = useBooksStore()

const bookId = route.params.bookId
const currentPage = ref(parseInt(route.query.page) || 1)
const totalPages = ref(100) // 假设总页数
const fontSize = ref(16)
const theme = ref('light')
const isFullscreen = ref(false)
const showToolbar = ref(true)
const showTocDrawer = ref(false)
const loading = ref(false)

const book = computed(() => booksStore.currentBook)
const bookContent = ref('')

const progressPercentage = computed(() => {
  return Math.round((currentPage.value / totalPages.value) * 100)
})

const currentChapter = computed(() => {
  if (!book.value?.toc) return null
  
  for (let i = book.value.toc.length - 1; i >= 0; i--) {
    if (currentPage.value >= book.value.toc[i].page) {
      return book.value.toc[i]
    }
  }
  return null
})

const goBack = () => {
  router.push(`/book/${bookId}`)
}

    const prevPage = () => {
      if (currentPage.value > 1) {
        currentPage.value--
        // 阅读进度功能已隐藏
      }
    }

    const nextPage = () => {
      if (currentPage.value < totalPages.value) {
        currentPage.value++
        // 阅读进度功能已隐藏
      }
    }

const zoomIn = () => {
  if (fontSize.value < 24) {
    fontSize.value += 2
  }
}

const zoomOut = () => {
  if (fontSize.value > 14) {
    fontSize.value -= 2
  }
}

const toggleFullscreen = () => {
  isFullscreen.value = !isFullscreen.value
  if (isFullscreen.value) {
    document.documentElement.requestFullscreen?.()
  } else {
    document.exitFullscreen?.()
  }
}

const toggleToolbar = () => {
  showToolbar.value = !showToolbar.value
}

const handlePageChange = (page) => {
  currentPage.value = page
  
}

const addBookmark = () => {
  // 添加书签逻辑
  console.log('添加书签:', currentPage.value)
}

const showToc = () => {
  showTocDrawer.value = true
}

    const jumpToPage = (page) => {
      currentPage.value = page
      showTocDrawer.value = false
      // 阅读进度功能已隐藏
    }

// 阅读进度功能已隐藏

const loadBookContent = async () => {
  loading.value = true
  try {
    // 模拟加载书籍内容
    await new Promise(resolve => setTimeout(resolve, 500))
    bookContent.value = `
      <p>这是第 ${currentPage.value} 页的内容...</p>
      <p>书籍内容加载成功，这里是示例文本。</p>
      <p>继续阅读以查看更多内容。</p>
    `
  } catch (error) {
    console.error('加载书籍内容失败:', error)
  } finally {
    loading.value = false
  }
}

// 监听页面变化
watch(currentPage, () => {
  loadBookContent()
})

// 监听全屏状态变化
const handleFullscreenChange = () => {
  isFullscreen.value = !!document.fullscreenElement
}

onMounted(async () => {
  await booksStore.fetchBookDetail(bookId)
  
  loadBookContent()
  
  document.addEventListener('fullscreenchange', handleFullscreenChange)
})

onUnmounted(() => {
  document.removeEventListener('fullscreenchange', handleFullscreenChange)
  
})
</script>

<style scoped>
.reader-page {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: #f5f5f5;
}

.reader-toolbar {
  background: white;
  border-bottom: 1px solid #e4e7ed;
  padding: 10px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: transform 0.3s;
}

.reader-toolbar.hidden {
  transform: translateY(-100%);
}

.toolbar-left,
.toolbar-center,
.toolbar-right {
  display: flex;
  align-items: center;
  gap: 15px;
}

.book-title {
  font-weight: bold;
  color: #303133;
}

.page-info {
  color: #909399;
  font-size: 14px;
}

.reader-content {
  flex: 1;
  overflow: auto;
  transition: all 0.3s;
}

.reader-content.fullscreen {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 9999;
}

.content-wrapper {
  max-width: 800px;
  margin: 0 auto;
  padding: 40px 20px;
  line-height: 1.8;
  min-height: 100%;
}

/* 主题样式 */
.reader-content.light {
  background: white;
  color: #303133;
}

.reader-content.dark {
  background: #1a1a1a;
  color: #e0e0e0;
}

.reader-content.eye-care {
  background: #cce7cc;
  color: #333;
}

.chapter-title {
  text-align: center;
  margin-bottom: 30px;
  font-size: 1.5em;
  font-weight: bold;
}

.text-content {
  text-indent: 2em;
}

.text-content p {
  margin-bottom: 1em;
}

.loading-content,
.no-content {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100%;
}

.reader-footer {
  background: white;
  border-top: 1px solid #e4e7ed;
  padding: 15px 20px;
  transition: transform 0.3s;
}

.reader-footer.hidden {
  transform: translateY(100%);
}

.progress-container {
  margin-bottom: 15px;
}

.progress-info {
  display: flex;
  justify-content: space-between;
  color: #909399;
  font-size: 12px;
  margin-top: 5px;
}

.footer-actions {
  display: flex;
  justify-content: center;
  gap: 10px;
}

.toc-list {
  padding: 10px;
}

.toc-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 8px;
  border-bottom: 1px solid #f0f0f0;
  cursor: pointer;
  transition: background-color 0.3s;
}

.toc-item:hover {
  background-color: #f5f7fa;
}

.toc-item.active {
  background-color: #ecf5ff;
  color: #409eff;
}

.chapter-title {
  flex: 1;
  font-size: 14px;
}

.chapter-page {
  color: #909399;
  font-size: 12px;
}
</style>
