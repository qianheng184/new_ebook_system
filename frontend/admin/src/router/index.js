import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

// 路由组件
import Login from '@/views/Login.vue'
import Dashboard from '@/views/Dashboard.vue'
import BookManagement from '@/views/BookManagement.vue'
import BookImport from '@/views/BookImport.vue'
import Settings from '@/views/Settings.vue'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: { requiresAuth: false }
  },
  {
    path: '/',
    redirect: '/dashboard',
    meta: { requiresAuth: true }
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard,
    meta: { requiresAuth: true, title: '数据大屏' }
  },
  {
    path: '/books',
    name: 'BookManagement',
    component: BookManagement,
    meta: { requiresAuth: true, title: '图书管理' }
  },
  {
    path: '/books/import',
    name: 'BookImport',
    component: BookImport,
    meta: { requiresAuth: true, title: '图书导入' }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: Settings,
    meta: { requiresAuth: true, title: '系统设置' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login')
  } else if (to.path === '/login' && authStore.isAuthenticated) {
    next('/dashboard')
  } else {
    next()
  }
})

export default router