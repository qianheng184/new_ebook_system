<template>
  <AdminLayout>
    <div class="book-import">
      <el-card shadow="hover">
        <template #header>
          <div class="import-header">
            <h3>批量导入图书</h3>
            <el-button type="primary" link @click="downloadTemplate">
              <el-icon><Download /></el-icon>
              下载模板
            </el-button>
          </div>
        </template>

        <el-alert
          title="按照模板准备 CSV 文件，推荐先试用'一键导入示例数据'快速体验。"
          type="info"
          show-icon
          style="margin-bottom:12px"
        />

        <!-- 工具栏：拖拽上传 + 一键导入示例 -->
        <div class="import-toolbar">
          <el-button type="success" @click="importSampleData" :loading="importingSample">
            <el-icon><Download /></el-icon>
            一键导入示例数据
          </el-button>
          <span class="tip">或上传你的 CSV 文件：</span>
        </div>

        <!-- 拖拽上传区域 -->
        <el-upload
          class="upload-area"
          drag
          :show-file-list="false"
          :before-upload="beforeUpload"
          :http-request="handleUpload"
          accept=".csv"
        >
          <el-icon class="el-icon--upload"><UploadFilled /></el-icon>
          <div class="el-upload__text">
            将CSV文件拖到此处，或<em>点击上传</em>
          </div>
          <div class="el-upload__tip">
            支持CSV格式文件，文件大小不超过10MB
          </div>
        </el-upload>

        <!-- 兜底：普通文件选择器（防止浏览器不触发拖拽） -->
        <div class="fallback-input">
          <input type="file" accept=".csv" @change="onFileChange" />
        </div>

        <!-- 上传进度 -->
        <div v-if="uploadProgress > 0" class="upload-progress">
          <el-progress
            :percentage="uploadProgress"
            :status="uploadStatus"
            :stroke-width="8"
          />
          <div v-if="uploadResult" class="upload-result">
            <el-alert
              :title="`导入完成：成功 ${uploadResult.success_count} 条，失败 ${uploadResult.failed_count} 条`"
              :type="uploadResult.failed_count === 0 ? 'success' : 'warning'"
              show-icon
              closable
            />
            
            <div v-if="uploadResult.errors && uploadResult.errors.length > 0" class="error-details">
              <h4>错误详情：</h4>
              <el-table :data="uploadResult.errors" size="small">
                <el-table-column prop="row" label="行号" width="80" />
                <el-table-column prop="message" label="错误信息" />
              </el-table>
              <div style="margin-top:10px; text-align:right;">
                <el-button size="small" @click="downloadErrorsCSV">
                  下载错误详情 CSV
                </el-button>
              </div>
            </div>
          </div>
        </div>

        <!-- 导入说明 -->
        <el-collapse class="import-guide">
          <el-collapse-item title="CSV文件格式说明" name="1">
            <div class="guide-content">
              <p>CSV文件应包含以下列（带*为必填项）：</p>
              <el-table :data="csvFormat" border size="small">
                <el-table-column prop="field" label="字段名" width="120" />
                <el-table-column prop="required" label="必填" width="60" />
                <el-table-column prop="description" label="说明" />
                <el-table-column prop="example" label="示例" width="150" />
              </el-table>
              
              <p class="guide-tip">
                <el-icon><InfoFilled /></el-icon>
                注意：ISBN必须唯一，重复的ISBN会被跳过
              </p>
            </div>
          </el-collapse-item>
        </el-collapse>
      </el-card>
    </div>
  </AdminLayout>
</template>

<script setup>
import { ref } from 'vue'
import { useBooksStore } from '@/stores/books'
import { ElMessage } from 'element-plus'
import AdminLayout from '@/components/layout/AdminLayout.vue'
import {
  Download,
  UploadFilled,
  InfoFilled
} from '@element-plus/icons-vue'

// 调试日志
console.log('BookImport组件已加载')

const booksStore = useBooksStore()
const uploadProgress = ref(0)
const uploadStatus = ref('')
const uploadResult = ref(null)
const importingSample = ref(false)

const csvFormat = [
  {
    field: '书名',
    required: '是',
    description: '图书名称',
    example: '活着'
  },
  {
    field: '作者',
    required: '是',
    description: '图书作者',
    example: '余华'
  },
  {
    field: 'ISBN',
    required: '是',
    description: '国际标准书号',
    example: '9787506365437'
  },
  {
    field: '出版社',
    required: '否',
    description: '出版单位',
    example: '作家出版社'
  },
  {
    field: '出版年份',
    required: '否',
    description: '出版年份',
    example: '2012'
  },
  {
    field: '分类',
    required: '否',
    description: '图书分类',
    example: '文学'
  },
  {
    field: '库存数量',
    required: '否',
    description: '库存数量，默认1',
    example: '5'
  },
  {
    field: '简介',
    required: '否',
    description: '图书简介',
    example: '余华代表作...'
  }
]

// 上传前验证
const beforeUpload = (file) => {
  console.log('验证文件:', file)
  const isCSV = file.type === 'text/csv' || file.name.endsWith('.csv')
  const isLt10M = file.size / 1024 / 1024 < 10

  if (!isCSV) {
    ElMessage.error('只能上传CSV文件!')
    return false
  }
  if (!isLt10M) {
    ElMessage.error('文件大小不能超过10MB!')
    return false
  }
  
  return true
}

// 处理上传
const handleUpload = async (options) => {
  const { file } = options
  console.log('开始上传文件:', file)
  
  uploadProgress.value = 0
  uploadStatus.value = ''
  uploadResult.value = null
  
  try {
    // 模拟上传进度
    const progressInterval = setInterval(() => {
      if (uploadProgress.value < 90) {
        uploadProgress.value += 10
      }
    }, 200)
    
    // 实际调用API
    const result = await booksStore.importBooks(file)
    console.log('导入结果:', result)
    
    clearInterval(progressInterval)
    uploadProgress.value = 100
    uploadStatus.value = result.failed_count === 0 ? 'success' : 'warning'
    uploadResult.value = result
    
    if (result.failed_count === 0) {
      ElMessage.success(`成功导入 ${result.success_count} 本图书`)
    } else {
      ElMessage.warning(`导入完成，成功 ${result.success_count} 本，失败 ${result.failed_count} 本`)
    }
  } catch (error) {
    console.error('导入失败:', error)
    uploadProgress.value = 0
    uploadStatus.value = 'exception'
    ElMessage.error('导入失败：' + (error.response?.data?.message || error.message))
  }
}

const onFileChange = async (e) => {
  const file = e.target.files?.[0]
  if (!file) return
  if (!beforeUpload(file)) return
  await handleUpload({ file })
}

// 一键导入示例数据
const importSampleData = async () => {
  try {
    console.log('开始导入示例数据')
    importingSample.value = true
    const res = await booksStore.importSample()
    console.log('示例数据导入结果:', res)
    uploadResult.value = res
    uploadProgress.value = 100
    uploadStatus.value = res.failed_count === 0 ? 'success' : 'warning'
    ElMessage.success(`示例数据导入完成：成功 ${res.success_count} 条，失败 ${res.failed_count} 条`)
  } catch (error) {
    console.error('示例数据导入失败:', error)
    ElMessage.error('示例数据导入失败：' + (error.response?.data?.message || error.message))
  } finally {
    importingSample.value = false
  }
}

// 下载模板
const downloadTemplate = () => {
  console.log('下载模板')
  const headers = csvFormat.map(item => item.field).join(',')
  const example = csvFormat.map(item => item.example).join(',')
  const content = [headers, example].join('\n')
  
  const blob = new Blob(['\ufeff' + content], { type: 'text/csv;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = '图书导入模板.csv'
  link.click()
  URL.revokeObjectURL(url)
}

// 下载错误详情为 CSV
const downloadErrorsCSV = () => {
  if (!uploadResult.value?.errors?.length) return
  const rows = uploadResult.value.errors
  const headers = ['row', 'message']
  const csv = [headers.join(','), ...rows.map(r => `${r.row},"${(r.message||'').replace(/"/g,'""')}"`)].join('\n')
  const blob = new Blob(['\ufeff' + csv], { type: 'text/csv;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = '导入错误详情.csv'
  link.click()
  URL.revokeObjectURL(url)
}
</script>

<style scoped>
.book-import {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
  background: white;
  border-radius: 8px;
}

.import-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.upload-area {
  margin-bottom: 20px;
}

.import-toolbar { 
  display:flex; 
  align-items:center; 
  gap:12px; 
  margin-bottom:12px 
}

.import-toolbar .tip { 
  color:#909399 
}

.fallback-input { 
  margin-top: 6px; 
}

.upload-progress {
  margin: 20px 0;
}

.upload-result {
  margin-top: 20px;
}

.error-details {
  margin-top: 16px;
}

.error-details h4 {
  margin-bottom: 12px;
  color: #f5222d;
}

.import-guide {
  margin-top: 20px;
}

.guide-content {
  padding: 0 20px;
}

.guide-tip {
  margin-top: 12px;
  color: #faad14;
  display: flex;
  align-items: center;
  gap: 8px;
}
</style>
