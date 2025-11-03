<template>
  <AdminLayout>
  <div class="dashboard">
      <!-- 统计卡片 -->
      <div class="stats-grid">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="color: #1890ff;">
              <el-icon><Collection /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.total_books || 0 }}</div>
              <div class="stat-label">图书总数</div>
            </div>
          </div>
        </el-card>
        
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="color: #52c41a;">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.today_visits || 0 }}</div>
              <div class="stat-label">今日访问</div>
            </div>
          </div>
        </el-card>
        
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="color: #faad14;">
              <el-icon><Reading /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.total_borrows || 0 }}</div>
              <div class="stat-label">借阅次数</div>
            </div>
          </div>
        </el-card>
        
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="color: #f5222d;">
              <el-icon><Plus /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.new_books_7days || 0 }}</div>
              <div class="stat-label">7日新增</div>
            </div>
          </div>
        </el-card>
      </div>

      <!-- 图表区域 -->
      <div class="charts-grid">
        <el-card class="chart-card">
          <template #header>
            <div class="chart-header">
              <span>访问趋势</span>
            </div>
          </template>
          <div ref="trendChart" style="height: 300px;"></div>
        </el-card>
        
        <el-card class="chart-card">
          <template #header>
            <div class="chart-header">
              <span>热门图书TOP10</span>
            </div>
          </template>
          <div ref="hotBooksChart" style="height: 300px;"></div>
        </el-card>

        <el-card class="chart-card">
          <template #header>
            <div class="chart-header">
              <span>分类分布</span>
            </div>
          </template>
          <div ref="categoryChart" style="height: 300px;"></div>
        </el-card>
      </div>

      <!-- 快速操作 -->
      <el-card class="quick-actions">
        <template #header>
          <div class="quick-actions-header">
            <span>快速操作</span>
          </div>
        </template>
        <div class="actions-grid">
          <el-button type="primary" @click="$router.push('/books')">
            <el-icon><Reading /></el-icon>
            图书管理
          </el-button>
          <el-button @click="$router.push('/books/import')">
            <el-icon><Upload /></el-icon>
            批量导入
          </el-button>
          <el-button @click="$router.push('/settings')">
            <el-icon><Setting /></el-icon>
            系统设置
          </el-button>
        </div>
      </el-card>
    </div>
  </AdminLayout>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import * as echarts from 'echarts'
import * as dashboardAPI from '@/api/dashboard'
import AdminLayout from '@/components/layout/AdminLayout.vue'
import {
  Collection,
  User,
  Reading,
  Plus,
  Upload,
  Setting
} from '@element-plus/icons-vue'

const stats = ref({})
const trendChart = ref()
const hotBooksChart = ref()
const categoryChart = ref()
let trendChartInstance = null
let hotBooksChartInstance = null
let categoryChartInstance = null

// 获取统计数据
const fetchStats = async () => {
  try {
    const response = await dashboardAPI.getDashboardStats()
    stats.value = response
  } catch (error) {
    console.error('获取统计数据失败:', error)
  }
}

// 初始化趋势图表
const initTrendChart = async () => {
  if (!trendChart.value) return
  
  trendChartInstance = echarts.init(trendChart.value)
  let option = {
    tooltip: {
      trigger: 'axis'
    },
    legend: {
      data: ['访问量', '借阅量']
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: []
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        name: '访问量',
        type: 'line',
        smooth: true,
        data: [],
        lineStyle: {
          color: '#1890ff'
        }
      },
      {
        name: '借阅量',
        type: 'line',
        smooth: true,
        data: [],
        lineStyle: {
          color: '#52c41a'
        }
      }
    ]
  }
  try {
    const data = await dashboardAPI.getTrends(7)
    option.xAxis.data = data.map(i => i.date)
    option.series[0].data = data.map(i => i.visits)
    option.series[1].data = data.map(i => i.borrows)
  } catch {}
  trendChartInstance.setOption(option)
}

// 初始化热门图书图表
const initHotBooksChart = async () => {
  if (!hotBooksChart.value) return
  
  hotBooksChartInstance = echarts.init(hotBooksChart.value)
  let option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: {
        type: 'shadow'
      }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'value'
    },
    yAxis: {
      type: 'category',
      data: []
    },
    series: [
      {
        name: '借阅次数',
        type: 'bar',
        data: [],
        itemStyle: {
          color: '#1890ff'
        }
      }
    ]
  }
  try {
    const list = await dashboardAPI.getHotBooks(10)
    option.yAxis.data = list.map(i => i.title).reverse()
    option.series[0].data = list.map(i => i.borrow_count).reverse()
  } catch {}
  hotBooksChartInstance.setOption(option)
}

// 初始化分类分布饼图
const initCategoryChart = async () => {
  if (!categoryChart.value) return
  categoryChartInstance = echarts.init(categoryChart.value)
  let option = {
    tooltip: { trigger: 'item' },
    legend: { orient: 'vertical', left: 'left' },
    series: [
      {
        name: '分类占比',
        type: 'pie',
        radius: '70%',
        center: ['50%', '55%'],
        data: [],
        emphasis: { itemStyle: { shadowBlur: 10, shadowOffsetX: 0, shadowColor: 'rgba(0, 0, 0, 0.5)' } }
      }
    ]
  }
  try {
    const data = await dashboardAPI.getCategoryDistribution()
    option.series[0].data = data
  } catch {}
  categoryChartInstance.setOption(option)
}

// 响应式调整图表大小
const handleResize = () => {
  trendChartInstance?.resize()
  hotBooksChartInstance?.resize()
  categoryChartInstance?.resize()
}

onMounted(() => {
  fetchStats()
  setTimeout(() => {
    initTrendChart()
    initHotBooksChart()
    initCategoryChart()
    window.addEventListener('resize', handleResize)
  }, 100)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  trendChartInstance?.dispose()
  hotBooksChartInstance?.dispose()
  categoryChartInstance?.dispose()
})
</script>

<style scoped>
.dashboard {
  max-width: 1200px;
  margin: 0 auto;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 20px;
}

.stat-card {
  border-radius: 8px;
}

.stat-content {
  display: flex;
  align-items: center;
  gap: 16px;
}

.stat-icon {
  font-size: 48px;
}

.stat-value {
  font-size: 32px;
  font-weight: bold;
  color: #000000e0;
}

.stat-label {
  color: #00000073;
  font-size: 14px;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 20px;
  margin-bottom: 20px;
}

.chart-card {
  border-radius: 8px;
}

.chart-header {
  font-weight: 600;
  color: #000000e0;
}

.quick-actions {
  border-radius: 8px;
}

.quick-actions-header {
  font-weight: 600;
  color: #000000e0;
}

.actions-grid {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

@media (max-width: 768px) {
  .charts-grid {
    grid-template-columns: 1fr;
  }
  
  .stats-grid {
    grid-template-columns: 1fr;
  }
}
</style>
