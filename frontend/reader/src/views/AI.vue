<template>
  <div class="ai-page">
    <!-- 顶部导航栏 -->
    <el-header class="header">
      <div class="header-content container">
        <div class="logo"><h1>电子书阅读系统</h1></div>
        <div class="nav">
          <div class="nav-links">
            <router-link to="/">首页</router-link>
            <router-link to="/books">书库</router-link>
            <router-link to="/ai">AI问答</router-link>
            <router-link v-if="!isAuthenticated" to="/login">登录</router-link>
            <el-dropdown v-else>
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

    <div class="workspace">
      <!-- 侧边历史记录 -->
      <aside :class="['sidebar', { collapsed }]">
        <div class="sidebar-header">
          <div class="brand" v-if="!collapsed">
            <el-icon><ChatRound /></el-icon>
            <span>馆藏助手</span>
          </div>
          <el-button text circle @click="collapsed = !collapsed">
            <el-icon v-if="!collapsed"><Fold /></el-icon>
            <el-icon v-else><Expand /></el-icon>
          </el-button>
        </div>

        <div class="sidebar-actions" v-if="!collapsed">
          <el-button type="primary" plain icon="Plus" @click="startNewSession" style="width:100%">开启新对话</el-button>
        </div>

        <div class="session-list" :class="{ compact: collapsed }">
          <template v-if="!collapsed">
            <div class="section-title">今天</div>
            <div v-if="groupedSessions.today.length" class="sessions">
              <div class="session-item" v-for="s in groupedSessions.today" :key="s.id" :class="{ active: s.id === sessionId }" @click="switchSession(s.id)">
                <el-icon class="bullet"><ChatDotRound /></el-icon>
                <span class="title" :title="s.title">{{ s.title }}</span>
                <span class="time">{{ s.time }}</span>
              </div>
            </div>
            <div class="section-title">昨天</div>
            <div v-if="groupedSessions.yesterday.length" class="sessions">
              <div class="session-item" v-for="s in groupedSessions.yesterday" :key="s.id" :class="{ active: s.id === sessionId }" @click="switchSession(s.id)">
                <el-icon class="bullet"><ChatDotRound /></el-icon>
                <span class="title" :title="s.title">{{ s.title }}</span>
                <span class="time">{{ s.time }}</span>
              </div>
            </div>
            <div class="section-title">7 天内</div>
            <div v-if="groupedSessions.week.length" class="sessions">
              <div class="session-item" v-for="s in groupedSessions.week" :key="s.id" :class="{ active: s.id === sessionId }" @click="switchSession(s.id)">
                <el-icon class="bullet"><ChatDotRound /></el-icon>
                <span class="title" :title="s.title">{{ s.title }}</span>
                <span class="time">{{ s.time }}</span>
              </div>
            </div>
          </template>
          <template v-else>
            <div class="sessions compact">
              <div class="session-dot" v-for="s in sessions" :key="s.id" :title="s.title" @click="switchSession(s.id)"></div>
            </div>
          </template>
        </div>

        <div class="sidebar-footer" v-if="!collapsed">
          <div class="user">
            <el-avatar :size="28" :src="user?.avatar" />
            <span class="name">{{ user?.username || '访客' }}</span>
          </div>
        </div>
      </aside>

      <!-- 主对话区 -->
      <main class="chat-area" :class="{ collapsed }">
        <div class="chat-scroll" ref="chatRef">
          <div v-if="messages.length === 0" class="welcome">
            <el-icon class="bot"><Service /></el-icon>
            <div class="title">今天有什么可以帮到你？</div>
            <div class="tips muted">可向我咨询图书推荐、借阅规则、开放时间等</div>
          </div>

          <div v-for="(msg,idx) in messages" :key="idx" :class="['msg', msg.role]">
            <div class="avatar">
              <el-avatar v-if="msg.role==='user'" size="small" icon="User"/>
              <el-avatar v-else size="small" icon="Service"/>
            </div>
            <div class="bubble" v-html="format(msg.content)"></div>
          </div>

          <div v-if="relatedBooks.length" class="related">
            <div class="related-title">相关推荐</div>
            <div class="related-list">
              <div class="related-item" v-for="b in relatedBooks" :key="b.id" @click="goToBook(b.id)">
                <div class="title">{{ b.title }}</div>
                <div class="author">{{ b.author }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- 输入框卡片 -->
        <div class="composer">
          <div class="quick" v-if="messages.length === 0">
            <el-tag @click="useQuick('有什么推荐书籍？')" round>热门推荐</el-tag>
            <el-tag @click="useQuick('如何借阅图书？')" round type="success">借阅规则</el-tag>
            <el-tag @click="useQuick('今天开放时间？')" round type="info">开放时间</el-tag>
          </div>
          <div class="input-card">
            <el-input v-model="input" :disabled="loading" placeholder="给馆藏助手发送消息" @keyup.enter="send">
              <template #append>
                <el-button type="primary" :loading="loading" @click="send"><el-icon><Promotion /></el-icon></el-button>
              </template>
            </el-input>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, nextTick, watch, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { sendMessage } from '@/api/ai'

const router = useRouter()
const authStore = useAuthStore()
const isAuthenticated = computed(() => authStore.isAuthenticated)
const user = computed(() => authStore.user)

// Sidebar state and sessions
const collapsed = ref(false)
const sessions = ref(loadSessions())
const sessionId = ref(localStorage.getItem('ai_session_id') || sessions.value[0]?.id || '')

// Chat state
const messages = ref(loadMessages(sessionId.value))
const relatedBooks = ref([])
const input = ref('')
const loading = ref(false)
const chatRef = ref()

function uuid() {
  if (crypto?.randomUUID) return crypto.randomUUID()
  return 'xxxxxxx-xxxx-4xxx-yxxx-xxxxxxxx'.replace(/[xy]/g, c => {
    const r = Math.random() * 16 | 0, v = c === 'x' ? r : (r & 0x3 | 0x8)
    return v.toString(16)
  })
}

function loadSessions() {
  try { return JSON.parse(localStorage.getItem('ai_sessions') || '[]') } catch { return [] }
}
function saveSessions() {
  localStorage.setItem('ai_sessions', JSON.stringify(sessions.value))
}
function loadMessages(id) {
  if (!id) return []
  try { return JSON.parse(localStorage.getItem('ai_msgs_' + id) || '[]') } catch { return [] }
}
function saveMessages() {
  if (!sessionId.value) return
  localStorage.setItem('ai_msgs_' + sessionId.value, JSON.stringify(messages.value))
}

function startNewSession() {
  const id = uuid()
  const s = { id, title: '新的对话', updatedAt: Date.now() }
  sessions.value.unshift(s)
  saveSessions()
  sessionId.value = id
  localStorage.setItem('ai_session_id', id)
  messages.value = []
}

function switchSession(id) {
  if (id === sessionId.value) return
  sessionId.value = id
  localStorage.setItem('ai_session_id', id)
  messages.value = loadMessages(id)
  nextTick(() => scrollToBottom())
}

const groupedSessions = computed(() => {
  const today = []
  const yesterday = []
  const week = []
  const now = new Date()
  const startOfToday = new Date(now.getFullYear(), now.getMonth(), now.getDate()).getTime()
  const startOfYesterday = startOfToday - 24*60*60*1000
  const startOfWeek = startOfToday - 7*24*60*60*1000
  sessions.value.forEach(s => {
    const t = s.updatedAt || 0
    const time = new Date(t)
    const item = { ...s, time: time.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }) }
    if (t >= startOfToday) today.push(item)
    else if (t >= startOfYesterday && t < startOfToday) yesterday.push(item)
    else if (t >= startOfWeek) week.push(item)
  })
  return { today, yesterday, week }
})

const scrollToBottom = async () => {
  await nextTick()
  chatRef.value?.scrollTo({ top: chatRef.value.scrollHeight, behavior: 'smooth' })
}

const format = (s) => (s || '').replace(/\n/g, '<br/>')

const send = async () => {
  const q = input.value.trim()
  if (!q) return
  if (!sessionId.value) startNewSession()
  messages.value.push({ role: 'user', content: q })
  input.value = ''
  loading.value = true
  saveMessages()
  updateSessionTitleFromFirst()
  await scrollToBottom()
  try {
    const res = await sendMessage({ question: q, session_id: sessionId.value || undefined })
    messages.value.push({ role: 'ai', content: res.answer })
    if (res.session_id && res.session_id !== sessionId.value) {
      sessionId.value = res.session_id
      localStorage.setItem('ai_session_id', res.session_id)
    }
    relatedBooks.value = res.related_books || []
  } catch (e) {
    messages.value.push({ role: 'ai', content: '抱歉，AI服务暂不可用，请稍后再试。' })
  } finally {
    loading.value = false
    sessions.value = sessions.value.map(s => s.id === sessionId.value ? { ...s, updatedAt: Date.now() } : s)
    saveSessions()
    saveMessages()
    scrollToBottom()
  }
}

function updateSessionTitleFromFirst() {
  const s = sessions.value.find(x => x.id === sessionId.value)
  if (!s) return
  if (s.title === '新的对话') {
    const first = messages.value.find(m => m.role === 'user')
    if (first) {
      s.title = (first.content || '').slice(0, 18)
      s.updatedAt = Date.now()
      saveSessions()
    }
  }
}

const useQuick = (text) => { input.value = text; send() }
const goToBook = (id) => router.push(`/book/${id}`)
const handleLogout = async () => { await authStore.logoutUser(); router.push('/') }

// keep sessions sorted by updatedAt
watch(sessions, (val) => {
  val.sort((a,b) => (b.updatedAt||0) - (a.updatedAt||0))
}, { deep: true })

onMounted(() => {
  // ensure at least one session exists for UX, but not necessary
})
</script>

<style scoped>
.ai-page { min-height: 100vh; background: #f8f9fb; display:flex; flex-direction:column; }
.header { background: #fff; border-bottom: 1px solid #e6e8eb; }
.header .header-content { height:60px; display:flex; align-items:center; justify-content:space-between; }
.logo h1 { color: var(--color-primary); margin:0; font-size:18px }
.nav-links { display:flex; gap:20px; align-items:center; }
.nav-links a { color:#606266; text-decoration:none; }
.nav-links a:hover { color: var(--color-primary) }
.user-info { display:flex; gap:8px; align-items:center; cursor:pointer }

.workspace { display:flex; height: calc(100vh - 60px); }

/* Sidebar */
.sidebar { width: 280px; border-right:1px solid #eef0f3; background:#fff; display:flex; flex-direction:column; transition: width .2s ease; }
.sidebar.collapsed { width: 64px; }
.sidebar-header { height:56px; display:flex; align-items:center; justify-content:space-between; padding:0 12px; border-bottom:1px solid #f1f2f4; }
.brand { display:flex; align-items:center; gap:8px; color:#1f2d3d; font-weight:600; }
.sidebar-actions { padding:10px 12px; }
.session-list { flex:1; overflow:auto; padding: 8px 8px; }
.section-title { color:#909399; font-size:12px; padding:6px 8px; }
.sessions { display:flex; flex-direction:column; gap:4px; }
.session-item { display:flex; align-items:center; gap:8px; padding:8px 10px; border-radius:8px; cursor:pointer; }
.session-item .title { flex:1; color:#303133; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.session-item .time { color:#babec5; font-size:12px }
.session-item:hover { background:#f7f9fc }
.session-item.active { background:#eef6ff; }
.session-item .bullet { color:#1e88e5 }
.sessions.compact { display:flex; flex-direction:column; align-items:center; gap:10px; padding:10px 0 }
.session-dot { width:8px; height:8px; border-radius:50%; background:#c0c4cc }

.sidebar-footer { padding:10px 12px; border-top:1px solid #f1f2f4; }
.user { display:flex; align-items:center; gap:8px; color:#606266 }
.name { font-size:13px }

/* Chat area */
.chat-area { flex:1; position:relative; display:flex; flex-direction:column; align-items:center; }
.chat-scroll { width: min(920px, 100%); padding: 16px 16px 140px; overflow:auto; }
.welcome { display:flex; flex-direction:column; align-items:center; justify-content:center; height: 38vh; color:#1f2d3d }
.welcome .bot { font-size:28px; color: var(--color-primary); margin-bottom:10px }
.welcome .title { font-size:22px; font-weight:700; margin-bottom:6px }
.welcome .tips { font-size:13px }

.msg { display:flex; gap:10px; margin:12px 0; }
.msg .bubble { max-width: 72%; padding: 12px 14px; border-radius:12px; line-height:1.7; box-shadow: var(--shadow-sm); }
.msg.user { justify-content:flex-end }
.msg.user .bubble { background:#1e88e5; color:#fff; border-top-right-radius:4px }
.msg.ai { justify-content:flex-start }
.msg.ai .bubble { background:#fff; color:#303133; border-top-left-radius:4px; border:1px solid #eef0f3 }

.related { margin-top:12px; width:min(920px,100%) }
.related-title { color:#909399; font-size:13px; margin-bottom:6px }
.related-list { display:flex; gap:10px; flex-wrap:wrap }
.related-item { background:#fafafa; border:1px solid #eee; border-radius:8px; padding:10px 12px; cursor:pointer }
.related-item .title { font-weight:600; }
.related-item .author { color:#909399; font-size:12px }

.composer { position: fixed; left: 280px; right: 20px; bottom: 18px; display:flex; flex-direction:column; align-items:center; gap:10px; transition:left .2s ease }
.chat-area.collapsed .composer { left: 64px; }
.composer .quick { display:flex; gap:8px }
.input-card { width: min(920px, calc(100% - 120px)); background:#fff; border:1px solid #eef0f3; border-radius:16px; padding:8px; box-shadow: var(--shadow-md) }
.input-card :deep(.el-input__wrapper) { box-shadow:none; }
</style>
