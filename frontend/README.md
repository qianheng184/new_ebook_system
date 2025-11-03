# 电子书阅读系统 - 前端项目

## 项目概述

电子书阅读系统前端包含两个独立的应用：

1. **后台管理系统 (admin)** - 用于管理员管理书籍、用户、系统设置等
2. **读者网站 (reader)** - 面向普通用户的电子书阅读平台

## 技术栈

### 后台管理系统 (admin)
- **框架**: Vue 3 + Vite
- **UI组件库**: Element Plus
- **状态管理**: Pinia
- **路由**: Vue Router
- **HTTP客户端**: Axios
- **构建工具**: Vite

### 读者网站 (reader)
- **框架**: Vue 3 + Vite
- **UI组件库**: Element Plus
- **状态管理**: Pinia
- **路由**: Vue Router
- **HTTP客户端**: Axios
- **构建工具**: Vite

## 项目结构

```
frontend/
├── admin/                    # 后台管理系统
│   ├── src/
│   │   ├── api/             # API接口
│   │   ├── components/      # 公共组件
│   │   ├── router/          # 路由配置
│   │   ├── stores/          # 状态管理
│   │   ├── views/           # 页面组件
│   │   ├── App.vue          # 根组件
│   │   └── main.js          # 入口文件
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
├── reader/                   # 读者网站
│   ├── src/
│   │   ├── api/             # API接口
│   │   ├── components/      # 公共组件
│   │   ├── router/          # 路由配置
│   │   ├── stores/          # 状态管理
│   │   ├── utils/           # 工具函数
│   │   ├── views/           # 页面组件
│   │   ├── App.vue          # 根组件
│   │   └── main.js          # 入口文件
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
└── README.md
```

## 功能特性

### 后台管理系统功能
- ✅ 用户认证（登录/登出）
- ✅ 仪表盘数据统计
- ✅ 书籍管理（增删改查）
- ✅ 书籍批量导入
- ✅ 系统设置管理
- ✅ 响应式布局设计

### 读者网站功能
- ✅ 用户注册/登录
- ✅ 首页推荐和轮播图
- ✅ 书籍分类浏览
- ✅ 智能搜索功能
- ✅ 书籍详情页面
- ✅ 在线阅读器
- ✅ 阅读进度保存
- ✅ 响应式设计

## 安装和运行

### 环境要求
- Node.js >= 16.0.0
- npm >= 7.0.0

### 安装依赖

#### 后台管理系统
```bash
cd admin
npm install
```

#### 读者网站
```bash
cd reader
npm install
```

### 开发环境运行

#### 后台管理系统
```bash
cd admin
npm run dev
```
访问地址：http://localhost:3000

#### 读者网站
```bash
cd reader
npm run dev
```
访问地址：http://localhost:3001

### 生产环境构建

#### 后台管理系统
```bash
cd admin
npm run build
```

#### 读者网站
```bash
cd reader
npm run build
```

## API配置

### 环境变量配置

#### 后台管理系统 (.env)
```env
VITE_API_BASE_URL=http://localhost:8000/api
```

#### 读者网站 (.env)
```env
VITE_API_BASE_URL=http://localhost:8000/api
```

### 代理配置

开发环境已配置代理，将 `/api` 请求代理到后端服务：

```javascript
// vite.config.js
server: {
  proxy: {
    '/api': {
      target: 'http://localhost:8000',
      changeOrigin: true
    }
  }
}
```

## 页面路由

### 后台管理系统路由
- `/` - 登录页面
- `/dashboard` - 仪表盘
- `/books` - 书籍管理
- `/books/import` - 书籍导入
- `/settings` - 系统设置

### 读者网站路由
- `/` - 首页
- `/books` - 书库页面
- `/book/:id` - 书籍详情
- `/reader/:bookId` - 阅读器
- `/search` - 搜索页面
- `/login` - 用户登录
- `/register` - 用户注册

## 状态管理

### 后台管理系统 Store
- `auth` - 用户认证状态
- `books` - 书籍数据管理
- `dashboard` - 仪表盘数据

### 读者网站 Store
- `auth` - 用户认证状态
- `books` - 书籍数据和阅读进度

## 组件说明

### 公共组件
- **布局组件**: 统一的页面布局结构
- **导航组件**: 顶部导航栏和侧边栏
- **表单组件**: 统一的表单样式和验证
- **表格组件**: 数据表格和分页

### 页面组件
- **登录/注册**: 用户认证页面
- **首页**: 内容展示和导航
- **书籍列表**: 书籍展示和筛选
- **书籍详情**: 详细信息展示
- **阅读器**: 在线阅读功能

## 开发规范

### 代码规范
- 使用 ESLint + Prettier 进行代码格式化
- 遵循 Vue 3 组合式 API 规范
- 组件命名使用 PascalCase
- 文件命名使用 kebab-case

### 提交规范
- feat: 新功能
- fix: 修复bug
- docs: 文档更新
- style: 代码格式调整
- refactor: 代码重构
- test: 测试相关

## 部署说明

### 开发环境
- 使用 Vite 开发服务器
- 支持热重载和快速构建
- 配置开发环境代理

### 生产环境
- 使用 Vite 进行构建优化
- 代码压缩和资源优化
- 静态资源 CDN 部署

## 浏览器兼容性

- Chrome >= 88
- Firefox >= 78
- Safari >= 14
- Edge >= 88

## 许可证

MIT License