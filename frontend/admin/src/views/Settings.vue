<template>
  <AdminLayout>
    <div class="settings">
      <el-card>
        <template #header>
          <div class="settings-header">
            <h3>系统设置</h3>
            <el-button type="primary" @click="handleSave">保存设置</el-button>
          </div>
        </template>

        <el-form
          :model="settingsForm"
          :rules="rules"
          ref="settingsFormRef"
          label-width="120px"
          class="settings-form"
        >
          <el-alert v-if="!loaded" title="正在加载配置..." type="info" show-icon style="margin-bottom:12px" />
          <!-- 基础信息 -->
          <el-divider content-position="left">基础信息</el-divider>
          
          <el-form-item label="图书馆名称" prop="name">
            <el-input
              v-model="settingsForm.name"
              placeholder="请输入图书馆名称"
              style="width: 400px"
            />
          </el-form-item>
          
          <el-form-item label="联系电话" prop="contact_phone">
            <el-input
              v-model="settingsForm.contact_phone"
              placeholder="请输入联系电话"
              style="width: 400px"
            />
          </el-form-item>
          
          <el-form-item label="联系邮箱" prop="contact_email">
            <el-input
              v-model="settingsForm.contact_email"
              placeholder="请输入联系邮箱"
              style="width: 400px"
            />
          </el-form-item>
          
          <el-form-item label="地址" prop="address">
            <el-input
              v-model="settingsForm.address"
              type="textarea"
              :rows="2"
              placeholder="请输入图书馆地址"
              style="width: 400px"
            />
          </el-form-item>
          
          <el-form-item label="开放时间" prop="opening_hours">
            <el-input
              v-model="settingsForm.opening_hours"
              type="textarea"
              :rows="2"
              placeholder="请输入开放时间"
              style="width: 400px"
            />
          </el-form-item>

          <!-- 系统参数 -->
          <el-divider content-position="left">系统参数</el-divider>
          
          <el-form-item label="借阅天数" prop="borrow_days">
            <el-input-number
              v-model="settingsForm.borrow_days"
              :min="1"
              :max="365"
              controls-position="right"
            />
            <span class="form-tip">天</span>
          </el-form-item>
          
          <el-form-item label="最大借阅数量" prop="max_borrow_books">
            <el-input-number
              v-model="settingsForm.max_borrow_books"
              :min="1"
              :max="20"
              controls-position="right"
            />
            <span class="form-tip">本</span>
          </el-form-item>

          <!-- AI配置 -->
          <el-divider content-position="left">AI问答配置</el-divider>
          
          <el-form-item label="启用AI问答">
            <el-switch
              v-model="settingsForm.ai_enabled"
              active-text="启用"
              inactive-text="禁用"
            />
          </el-form-item>
          
          <template v-if="settingsForm.ai_enabled">
            <el-form-item label="OpenAI API Key" prop="openai_api_key">
              <el-input
                v-model="settingsForm.openai_api_key"
                type="password"
                placeholder="请输入OpenAI API Key"
                show-password
                style="width: 400px"
              />
              <div class="form-tip">
                请确保API Key有足够的额度，且能正常访问OpenAI服务
              </div>
            </el-form-item>
            
            <el-form-item label="AI模型" prop="openai_model">
              <el-select v-model="settingsForm.openai_model" style="width: 200px">
                <el-option label="GPT-3.5 Turbo" value="gpt-3.5-turbo" />
                <el-option label="GPT-4" value="gpt-4" />
              </el-select>
            </el-form-item>
            
            <el-form-item label="温度参数" prop="ai_temperature">
              <el-slider
                v-model="settingsForm.ai_temperature"
                :min="0"
                :max="1"
                :step="0.1"
                show-stops
                style="width: 300px"
              />
              <div class="slider-value">{{ settingsForm.ai_temperature }}</div>
              <div class="form-tip">
                值越高回答越随机，值越低回答越确定
              </div>
            </el-form-item>
            
            <el-form-item>
              <el-button
                type="primary"
                :loading="testingAI"
                @click="handleTestAI"
              >
                测试连接
              </el-button>
              <div class="form-tip">
                测试AI服务是否正常连接
              </div>
            </el-form-item>
          </template>
        </el-form>
      </el-card>
    </div>
  </AdminLayout>
</template>

<script setup>
import { ref, reactive, onMounted, watch } from 'vue'
import { ElMessage } from 'element-plus'
import AdminLayout from '@/components/layout/AdminLayout.vue'
import * as settingsAPI from '@/api/settings'

const settingsFormRef = ref()
const testingAI = ref(false)
const loaded = ref(false)

const settingsForm = reactive({
  name: '',
  contact_phone: '',
  contact_email: '',
  address: '',
  opening_hours: '',
  borrow_days: 30,
  max_borrow_books: 5,
  ai_enabled: false,
  openai_api_key: '',
  openai_model: 'gpt-3.5-turbo',
  ai_temperature: 0.7
})

const rules = reactive({
  name: [{ required: true, message: '请输入图书馆名称', trigger: 'blur' }],
  contact_phone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }],
  contact_email: [
    { required: true, message: '请输入联系邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ]
})

// 加载设置（真实接口）
const loadSettings = async () => {
  try {
    const data = await settingsAPI.getConfig()
    Object.assign(settingsForm, data)
    loaded.value = true
  } catch (error) {
    ElMessage.error('加载设置失败')
  }
}

// 保存设置
const handleSave = async () => {
  if (!settingsFormRef.value) return
  
  try {
    const valid = await settingsFormRef.value.validate()
    if (!valid) return
    
    const saved = await settingsAPI.saveConfig(settingsForm)
    Object.assign(settingsForm, saved)
    ElMessage.success('设置已保存')
  } catch (error) {
    ElMessage.error('保存失败：' + (error.response?.data?.message || error.message))
  }
}

// 测试AI连接
const handleTestAI = async () => {
  if (!settingsForm.openai_api_key) {
    ElMessage.warning('请先输入OpenAI API Key')
    return
  }
  
  testingAI.value = true
  try {
    const res = await settingsAPI.testAI({
      api_key: settingsForm.openai_api_key,
      model: settingsForm.openai_model
    })
    if (res.success) {
      ElMessage.success(res.message || 'AI连接测试成功！')
    } else {
      ElMessage.error(res.message || 'AI连接测试失败')
    }
  } catch (error) {
    ElMessage.error('AI连接测试失败：' + (error.response?.data?.message || '请检查API Key和网络连接'))
  } finally {
    testingAI.value = false
  }
}

onMounted(() => {
  loadSettings()
})

// 实时保存：字段变化 800ms 防抖自动保存（符合“实时保存+发布按钮”）
let timer = null
watch(settingsForm, () => {
  if (timer) clearTimeout(timer)
  timer = setTimeout(async () => {
    try {
      await settingsAPI.saveConfig(settingsForm)
    } catch {}
  }, 800)
}, { deep: true })
</script>

<style scoped>
.settings {
  max-width: 800px;
  margin: 0 auto;
}

.settings-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.settings-form {
  max-width: 600px;
}

.form-tip {
  color: #999;
  font-size: 12px;
  margin-left: 8px;
}

.slider-value {
  width: 40px;
  text-align: center;
  color: #1890ff;
  font-weight: bold;
}

:deep(.el-divider__text) {
  font-size: 14px;
  color: #666;
}
</style>
