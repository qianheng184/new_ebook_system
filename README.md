# 图书馆智能管理系统

## 项目概览

**项目名称**：图书馆智能管理系统  
**核心定位**：为图书馆提供一键部署的官方网站和后台数据管理系统，无需开发即可拥有专业图书查询平台  
**目标用户**：各类图书馆、书店管理人员及其读者  
**使用场景**：图书查询、借阅管理和数据统计  

## 系统架构

```
library-system/
├── backend/                    # Django后端
│   ├── apps/                  # 应用模块
│   │   ├── accounts/          # 用户认证
│   │   ├── books/             # 图书管理
│   │   ├── categories/        # 分类管理
│   │   ├── borrowing/         # 借阅管理
│   │   ├── analytics/         # 数据统计
│   │   ├── dashboard/         # 数据大屏
│   │   ├── recommendations/   # 推荐系统
│   │   ├── settings/          # 系统设置
│   │   ├── uploads/           # 文件上传
│   │   └── ai/                # AI问答
│   ├── config/                # 项目配置
│   ├── utils/                 # 通用工具
│   ├── media/                 # 媒体文件
│   ├── logs/                  # 日志文件
│   └── requirements.txt       # Python依赖
├── frontend/                  # 前端项目
│   ├── admin/                 # 后台管理系统
│   └── reader/                # 读者网站
├── database/                  # 数据库相关
│   └── init-data/             # 初始数据
├── docker/                    # Docker配置
├── start.bat                  # Windows启动脚本
├── start.sh                   # Linux/Mac启动脚本
└── README.md                  # 项目文档
```

## 技术栈

### 后端
- **框架**: Python Django 4.2.7
- **API**: Django REST Framework 3.14.0
- **数据库**: SQLite3
- **认证**: JWT Token (djangorestframework-simplejwt)
- **跨域**: django-cors-headers
- **图片处理**: Pillow
- **数据处理**: pandas
- **AI服务**: OpenAI API

### 前端
- **框架**: Vue 3.3.8
- **构建工具**: Vite 5.0.4
- **UI组件库**: Element Plus 2.4.3
- **状态管理**: Pinia 2.1.7
- **路由**: Vue Router 4.2.5
- **HTTP客户端**: Axios 1.6.2
- **图表**: ECharts 5.4.3

## 核心功能

### 后台管理系统
- ✅ **数据大屏**: 核心数据统计、访问趋势、热门图书排行
- ✅ **图书管理**: 增删改查、CSV批量导入、分类管理
- ✅ **系统设置**: 图书馆信息配置、AI功能配置
- ✅ **借阅管理**: 借阅记录管理、库存管理
- ✅ **响应式设计**: 支持桌面、平板、手机

### 读者网站  
- ✅ **首页**: 智能搜索、热门推荐、新书展示
- ✅ **搜索页**: 高级筛选、多字段搜索、排序功能
- ✅ **图书详情**: 完整信息展示、库存状态、相关推荐
- ✅ **AI问答**: 基于馆藏的智能问答、常见问题推荐
- ✅ **响应式设计**: 支持桌面、平板、手机

### AI智能问答 (基于RAG)
- ✅ **关键词提取**: 从用户问题中智能提取关键词
- ✅ **数据库检索**: 根据关键词搜索相关馆藏图书
- ✅ **上下文构建**: 组合图书馆信息和检索结果
- ✅ **AI生成回答**: 调用OpenAI API生成个性化回答
- ✅ **对话历史**: 保存会话记录，支持上下文连续问答

## 快速启动

### 环境要求
- Python 3.8+
- Node.js 16.0+
- npm 7.0+

### 使用一键启动脚本 (推荐)

**Windows系统:**
```cmd
双击运行 start.bat
```

**Linux/Mac系统:**
```bash
chmod +x start.sh
./start.sh
```

脚本将自动：
1. 启动Django后端服务 (http://localhost:8000)
2. 启动后台管理系统 (http://localhost:5173)
3. 启动读者网站 (http://localhost:5174)

### 手动启动

#### 1. 后端服务

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 数据库迁移
python manage.py makemigrations
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# (可选) 导入示例数据
python manage.py import_books ../database/init-data/sample-books.csv

# 启动开发服务器
python manage.py runserver
```

后端服务将在 http://localhost:8000 运行

#### 2. 后台管理系统

```bash
cd frontend/admin
npm install
npm run dev
```
访问地址: http://localhost:5173

#### 3. 读者网站

```bash
cd frontend/reader
npm install
npm run dev
```
访问地址: http://localhost:5174

## 访问地址

- **后台管理系统**: http://localhost:5173
- **读者网站**: http://localhost:5174
- **后端API**: http://localhost:8000/api
- **Django管理后台**: http://localhost:8000/admin

## AI功能配置

系统支持基于OpenAI的AI问答功能，配置步骤：

1. **登录后台管理系统**
2. **进入“系统设置”页面**
3. **在“AI配置”区块**：
   - 开启“启用AI问答”开关
   - 输入OpenAI API Key
   - 选择模型（默认gpt-3.5-turbo）
   - 调整温度参数（默认0.7）
4. **点击“测试连接”按钮**
5. **测试成功后点击“保存”**
6. **配置立即生效，读者网站的AI问答功能可用**

### RAG（检索增强生成）流程

1. **关键词提取**: 从用户问题中提取书名、作者、分类等关键词
2. **数据库检索**: 根据关键词在数据库中搜索相关图书（前5本）
3. **上下文构建**: 组合图书馆信息 + 检索结果 + 用户问题
4. **AI生成**: 调用OpenAI API生成个性化回答
5. **返回结果**: 回答内容 + 相关图书列表

## 项目配置

### 后端配置
编辑 `backend/config/settings.py`:

```python
# 数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 文件上传配置
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# JWT配置
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=7),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=30),
}
```

### 前端配置
编辑对应项目的 `.env` 文件:

```env
# API基础地址
VITE_API_BASE_URL=http://localhost:8000/api
```

## 开发指南

### 后端开发
```bash
cd backend

# 创建新的Django应用
python manage.py startapp new_app

# 生成数据库迁移文件
python manage.py makemigrations

# 应用数据库迁移
python manage.py migrate

# 运行测试
python manage.py test
```

### 前端开发
```bash
# 后台管理系统开发
cd frontend/admin
npm run dev          # 开发服务器
npm run build        # 生产构建
npm run preview      # 预览生产构建

# 读者网站开发  
cd frontend/reader
npm run dev          # 开发服务器
npm run build        # 生产构建
npm run preview      # 预览生产构建
```

## API文档

后端API使用Django REST Framework自动生成API文档，访问地址:
- http://localhost:8000/api/docs/

主要API端点:
- `GET /api/books/` - 获取书籍列表
- `GET /api/books/{id}/` - 获取书籍详情
- `POST /api/auth/login/` - 用户登录
- `POST /api/auth/register/` - 用户注册
- `GET /api/books/search/` - 搜索书籍

## 部署说明

### 生产环境部署

1. **后端部署**
   - 使用Gunicorn + Nginx
   - 配置PostgreSQL数据库
   - 设置环境变量
   - 配置静态文件和媒体文件服务

2. **前端部署**
   - 构建生产版本: `npm run build`
   - 部署到Nginx或CDN
   - 配置API代理

### Docker部署 (可选)
项目支持Docker容器化部署，相关配置文件待补充。

## 许可证

MIT License

## 贡献指南

1. Fork本项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 联系方式

如有问题或建议，请创建Issue或联系开发团队。