# 项目需求文档

## 1. 项目概览
**项目名称**：图书馆智能管理系统
**核心定位**：为图书馆提供一键部署的官方网站和后台数据管理系统，无需开发即可拥有专业图书查询平台
**目标用户**：各类图书馆、书店管理人员及其读者，使用场景包括图书查询、借阅管理和数据统计
**类比参考**：像"图书馆OPAC系统"，但更侧重于快速部署和统一标准化管理

## 2. 技术栈要求
**前端偏好**：✔️ Vue 3
**UI框架**：✔️ Element Plus
**后端偏好**：✔️ Python Django
**数据库**：✔️ SQLite3
**部署要求**：✔️ 需要服务器

## 3.UI设计规范

### 后台管理系统 UI要求

#### 设计风格
**主题**：专业数据管理界面
**设计原则**：功能优先、操作高效、信息密集

#### 布局结构
```
┌─────────────────────────────────────────┐
│ 🏢 图书馆管理系统 v1.0      admin 👤 ▾ │ ← 顶部导航栏
├─────────────┬───────────────────────────┤
│             │                           │
│   📊 数据大屏   │                         │
│   📚 图书管理   │        主内容区           │ ← 数据表格/图表
│   ⚙️ 系统设置   │          (80%)           │
│             │                           │
│  侧边栏(20%)  │                           │
└─────────────┴───────────────────────────┘
```

#### 色彩体系
- **主色调**：#1890ff (专业蓝)
- **辅助色**：#52c41a (成功绿), #faad14 (警告黄), #f5222d (错误红)
- **背景色**：#f5f5f5 (浅灰)
- **文字色**：#000000e0 (85%黑), #00000073 (45%灰)

#### 组件规范

##### 1. 数据大屏页面
- **布局**：卡片网格布局
- **核心组件**：
  - 统计卡片 (4列)：图书总数、今日访问、借阅次数、新增图书
  - 折线图：7日访问趋势
  - 柱状图：热门图书TOP10
  - 饼图：图书分类分布

##### 2. 图书管理页面
- **搜索栏**：关键字搜索 + 分类筛选 + 状态筛选
- **操作栏**：批量导入CSV + 新增图书 + 批量删除
- **数据表格**：
  - 列：封面(缩略图)、书名、作者、ISBN、分类、库存状态、操作
  - 操作按钮：编辑、删除、查看详情
- **分页器**：每页20条，显示总数

##### 3. 图书导入页面
- **拖拽区域**：支持CSV文件拖拽上传
- **进度显示**：上传进度条 + 处理状态
- **结果反馈**：成功/失败统计 + 错误详情下载

##### 4. 系统设置页面
- **表单布局**：标签左对齐，输入框右对齐
- **字段分组**：基础信息、联系方式、系统参数、AI配置
- **保存机制**：实时保存 + 发布按钮
- **AI配置区**：
  - 启用/禁用开关
  - API Key输入框（密码框隐藏显示）
  - 模型选择下拉框（gpt-3.5-turbo / gpt-4）
  - 温度参数滑块（0.0-1.0）
  - “测试连接”按钮（点击后发送测试请求）

##### 交互反馈
- **加载状态**：表格骨架屏 + 按钮loading
- **操作确认**：删除二次确认对话框
- **成功提示**：右上角toast提示，3秒自动消失
- **错误处理**：表单校验红框 + 错误信息提示

---

### 读者网站 UI要求

#### 设计风格
**主题**：简洁友好的图书查询平台
**设计原则**：视觉舒适、操作直观、响应迅速

#### 布局结构
```
┌─────────────────────────────────────────┐
│ 📚 智慧图书馆  首页 图书查询 AI问答  登录 │ ← 顶部导航
├─────────────────────────────────────────┤
│                                          │
│           🔍 [搜索框] [高级筛选]         │ ← 英雄区搜索
│                                          │
│   热门推荐             新书上市          │ ← 内容区块
│   ┌──┐ ┌──┐ ┌──┐      ┌──┐ ┌──┐ ┌──┐  │
│   │  │ │  │ │  │      │  │ │  │ │  │  │
│   └──┘ └──┘ └──┘      └──┘ └──┘ └──┘  │
│                                          │
└─────────────────────────────────────────┘
                   页脚信息
```

#### 色彩体系
- **主色调**：#1e88e5 (清新蓝)
- **辅助色**：#43a047 (生机绿), #ffb300 (温暖黄)
- **背景色**：#ffffff (纯白), #f8f9fa (极浅灰)
- **文字色**：#212529 (深灰), #6c757d (中灰)

#### 组件规范

##### 1. 首页
- **英雄区**：
  - 背景：渐变蓝色背景
  - 搜索框：圆角大输入框，占宽度60%
  - 按钮："搜索图书" 主色按钮
- **推荐区**：
  - 热门推荐：6本图书，封面+书名+作者
  - 新书上市：6本图书，带"NEW"标签
  - 卡片悬停效果：轻微上浮阴影

##### 2. 搜索页面
- **筛选侧边栏** (25%)：
  - 分类树形选择
  - 出版年份范围
  - 馆藏状态单选
- **结果列表** (75%)：
  - 图书卡片：封面(左) + 信息(右)
  - 信息包含：书名、作者、出版年、简介(截断)、库存状态
  - 分页：底部居中，显示1-10页

##### 3. 图书详情页
- **布局**：两栏布局
- **左侧** (30%)：大封面图 + 立即借阅按钮
- **右侧** (70%)：
  - 书名 (H1)
  - 作者、出版社、出版年
  - ISBN、分类标签
  - 库存状态：绿色"可借阅"/红色"已借出"
  - 图书简介 (可展开)
  - 相关推荐 (底部)

##### 4. AI问答页面
- **对话界面**：
  - 用户消息：右侧，蓝色背景
  - AI回复：左侧，灰色背景
  - 输入区：底部固定，支持回车发送
- **快捷问题**：
  - "有什么推荐书籍？"
  - "如何借阅图书？"
  - "开放时间？"

#### 响应式设计
- **桌面** (>1024px)：完整布局
- **平板** (768px-1024px)：侧边栏收起为图标
- **手机** (<768px)：单栏布局，底部导航

#### 动效规范
- **页面切换**：淡入淡出，300ms
- **卡片悬停**：阴影加深 + 上移4px
- **加载状态**：骨架屏脉冲动画
- **按钮点击**：缩放0.95效果

---


## 4. 功能需求详述

### 4.1 核心功能模块

**模块名称**：后台管理系统 - 数据大屏
- 功能点1：核心数据统计展示（图书总数、读者访问量、借阅次数）
- 功能点2：数据趋势图表（访问量趋势、热门图书排行）
- 用户流程：登录后台 → 查看数据大屏 → 分析运营数据

**模块名称**：后台管理系统 - 图书管理
- 功能点1：CSV文件批量导入图书数据
- 功能点2：单本图书的增删改查操作
- 功能点3：图书分类管理和标签设置
- 用户流程：选择图书管理 → 上传CSV/手动添加 → 数据验证 → 保存发布

**模块名称**：后台管理系统 - 账户设置
- 功能点1：图书馆基本信息配置（名称、logo、联系方式）
- 功能点2：系统参数设置
- 用户流程：进入设置页面 → 修改信息 → 保存配置

**模块名称**：后台管理系统 - 发布部署
- 功能点1：一键发布功能
- 功能点2：发布状态监控
- 用户流程：确认数据无误 → 点击发布 → 等待同步完成

**模块名称**：读者网站 - 首页
- 功能点1：智能搜索框（支持书名、作者、ISBN等多字段）
- 功能点2：热门图书推荐轮播
- 功能点3：新书推荐展示
- 用户流程：访问首页 → 搜索图书/浏览推荐 → 进入详情页

**模块名称**：读者网站 - 搜索页
- 功能点1：高级筛选（分类、出版年份、馆藏状态）
- 功能点2：搜索结果分页展示
- 功能点3：排序功能（相关度、出版时间、借阅热度）
- 用户流程：输入关键词 → 应用筛选条件 → 查看结果列表

**模块名称**：读者网站 - 图书详情页
- 功能点1：完整图书信息展示
- 功能点2：库存状态实时显示
- 功能点3：相关图书推荐
- 用户流程：点击图书条目 → 查看详细信息 → 查看库存状态

**模块名称**：读者网站 - AI问答页
- 功能点1：基于馆藏的智能问答
- 功能点2：常见问题推荐
- 功能点3：对话历史记录
- 用户流程：输入问题 → AI分析回答 → 追问或重新提问

### 4.2 页面结构

**页面名称**：后台登录页
- **URL路径**：/admin/login/
- **核心元素**：
  - 登录表单：用户名/密码输入、记住我选项
  - 系统标识：图书馆名称和logo
- **数据来源**：Django认证API
- **用户交互**：输入凭证 → 提交验证 → 跳转后台

**页面名称**：后台数据大屏
- **URL路径**：/admin/dashboard/
- **核心元素**：
  - 数据卡片：关键指标展示
  - 趋势图表：访问量、借阅量变化
  - 热门图书榜：借阅排行TOP10
- **数据来源**：统计汇总API
- **用户交互**：查看数据 → 点击图表查看详情

**页面名称**：图书管理页
- **URL路径**：/admin/books/
- **核心元素**：
  - 操作工具栏：导入、新增、批量操作按钮
  - 图书表格：分页显示、搜索筛选
  - 编辑模态框：图书信息表单
- **数据来源**：图书CRUD API
- **用户交互**：搜索筛选 → 编辑操作 → 保存更改

**页面名称**：读者网站首页
- **URL路径**：/
- **核心元素**：
  - 导航栏：logo、菜单项、搜索入口
  - 英雄区：搜索框、背景图
  - 推荐区：热门图书、新书推荐卡片
- **数据来源**：推荐图书API、搜索API
- **用户交互**：搜索查询 → 浏览推荐 → 导航跳转

**页面名称**：搜索结果页
- **URL路径**：/search/
- **核心元素**：
  - 筛选侧边栏：分类、状态等筛选条件
  - 结果列表：图书卡片网格布局
  - 分页控件：页码导航
- **数据来源**：搜索API、筛选API
- **用户交互**：应用筛选 → 浏览结果 → 翻页查看

**页面名称**：图书详情页
- **URL路径**：/book/{id}/
- **核心元素**：
  - 图书封面和基本信息区
  - 库存状态指示器
  - 相关推荐栏
- **数据来源**：图书详情API、推荐API
- **用户交互**：查看详情 → 检查库存 → 浏览相关图书

**页面名称**：AI问答页
- **URL路径**：/ai-assistant/
- **核心元素**：
  - 对话界面：消息气泡布局
  - 输入框：问题输入和发送
  - 快捷问题推荐
- **数据来源**：AI对话API、知识库
- **用户交互**：输入问题 → 获取回答 → 继续对话

## 5. 数据模型设计

### 5.1 Book（图书）
```python
class Book(models.Model):
    # 基本信息
    title = models.CharField(max_length=200, verbose_name='书名')
    author = models.CharField(max_length=100, verbose_name='作者')
    isbn = models.CharField(max_length=13, unique=True, verbose_name='ISBN')
    publisher = models.CharField(max_length=100, verbose_name='出版社')
    publish_year = models.IntegerField(verbose_name='出版年份')
    
    # 分类和封面
    category = models.ForeignKey('categories.Category', on_delete=models.SET_NULL, null=True, verbose_name='分类')
    cover = models.ImageField(upload_to='covers/', blank=True, null=True, verbose_name='封面')
    description = models.TextField(blank=True, verbose_name='简介')
    
    # 库存信息
    stock_total = models.IntegerField(default=1, verbose_name='库存总数')
    stock_available = models.IntegerField(default=1, verbose_name='可借数量')
    
    # 统计信息
    borrow_count = models.IntegerField(default=0, verbose_name='借阅次数')
    view_count = models.IntegerField(default=0, verbose_name='浏览次数')
    
    # 时间戳
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    # 状态
    STATUS_CHOICES = [
        ('available', '可借阅'),
        ('unavailable', '已借出'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available', verbose_name='状态')
```

### 5.2 Category（分类）
```python
class Category(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name='分类名称')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children', verbose_name='父分类')
    order = models.IntegerField(default=0, verbose_name='排序')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
```

### 5.3 BorrowRecord（借阅记录）
```python
class BorrowRecord(models.Model):
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE, verbose_name='图书')
    reader_name = models.CharField(max_length=50, verbose_name='读者姓名')
    reader_contact = models.CharField(max_length=20, verbose_name='联系方式')
    borrow_date = models.DateTimeField(auto_now_add=True, verbose_name='借阅日期')
    due_date = models.DateTimeField(verbose_name='应还日期')  # 借阅时+30天
    return_date = models.DateTimeField(null=True, blank=True, verbose_name='实际归还日期')
    
    STATUS_CHOICES = [
        ('borrowed', '借出'),
        ('returned', '已还'),
        ('overdue', '逾期'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='borrowed', verbose_name='状态')
```

### 5.4 LibraryConfig（图书馆配置）
```python
class LibraryConfig(models.Model):
    # 基本信息
    name = models.CharField(max_length=100, verbose_name='图书馆名称')
    logo = models.ImageField(upload_to='logos/', blank=True, null=True, verbose_name='Logo')
    
    # 联系方式
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name='联系电话')
    contact_email = models.EmailField(blank=True, verbose_name='联系邮箱')
    address = models.CharField(max_length=200, blank=True, verbose_name='地址')
    opening_hours = models.TextField(blank=True, verbose_name='开放时间')
    
    # 系统参数
    borrow_days = models.IntegerField(default=30, verbose_name='借阅天数')
    max_borrow_books = models.IntegerField(default=5, verbose_name='最大借阅数量')
    
    # AI配置
    ai_enabled = models.BooleanField(default=False, verbose_name='启用AI问答')
    openai_api_key = models.CharField(max_length=200, blank=True, verbose_name='OpenAI API Key')
    openai_model = models.CharField(max_length=50, default='gpt-3.5-turbo', verbose_name='AI模型')
    ai_temperature = models.FloatField(default=0.7, verbose_name='AI温度参数')
    
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '图书馆配置'
        verbose_name_plural = '图书馆配置'
```

### 5.5 VisitLog（访问日志）
```python
class VisitLog(models.Model):
    page = models.CharField(max_length=50, verbose_name='页面路径')
    ip = models.GenericIPAddressField(verbose_name='IP地址')
    user_agent = models.TextField(blank=True, verbose_name='浏览器信息')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='访问时间', db_index=True)
```

### 5.6 ChatHistory（对话历史）
```python
class ChatHistory(models.Model):
    session_id = models.CharField(max_length=100, verbose_name='会话ID', db_index=True)
    question = models.TextField(verbose_name='用户问题')
    answer = models.TextField(verbose_name='AI回答')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
```

## 6. API接口规范

### 6.1 通用规范
- **基础路径**：`/api/`
- **认证方式**：JWT Token（后台管理）/ 无需认证（读者网站）
- **分页格式**：Django REST framework默认分页
  ```json
  {
    "count": 100,
    "next": "http://api.example.org/accounts/?page=4",
    "previous": "http://api.example.org/accounts/?page=2",
    "results": []
  }
  ```
- **错误响应**：
  ```json
  {
    "error": "错误类型",
    "message": "详细错误信息",
    "code": 400
  }
  ```

### 6.2 图书相关接口

#### 图书列表
```
GET /api/books/
参数:
  - search: 搜索关键词（书名、作者、ISBN）
  - category: 分类ID
  - status: 状态（available/unavailable）
  - ordering: 排序字段（-borrow_count/-created_at/-view_count）
  - page: 页码（默认1）
  - page_size: 每页数量（默认20）

响应:
{
  "count": 100,
  "next": "...",
  "previous": "...",
  "results": [
    {
      "id": 1,
      "title": "活着",
      "author": "余华",
      "isbn": "9787506365437",
      "publisher": "作家出版社",
      "publish_year": 2012,
      "category": {"id": 1, "name": "文学"},
      "cover": "http://example.com/media/covers/1.jpg",
      "description": "简介...",
      "stock_total": 5,
      "stock_available": 3,
      "borrow_count": 120,
      "status": "available",
      "created_at": "2025-10-01T10:00:00Z"
    }
  ]
}
```

#### 创建图书
```
POST /api/books/
请求头: Authorization: Bearer {token}
请求体:
{
  "title": "活着",
  "author": "余华",
  "isbn": "9787506365437",
  "publisher": "作家出版社",
  "publish_year": 2012,
  "category": 1,
  "stock_total": 5,
  "description": "简介..."
}

响应: 201 Created
{ "id": 1, "title": "活着", ... }
```

#### 图书详情
```
GET /api/books/{id}/
响应: 同创建图书响应格式
```

#### 更新图书
```
PUT /api/books/{id}/
请求头: Authorization: Bearer {token}
请求体: 同创建图书
响应: 200 OK
```

#### 删除图书
```
DELETE /api/books/{id}/
请求头: Authorization: Bearer {token}
响应: 204 No Content
```

#### CSV批量导入
```
POST /api/books/import/
请求头: 
  Authorization: Bearer {token}
  Content-Type: multipart/form-data
请求体:
  file: books.csv

响应: 200 OK
{
  "success_count": 10,
  "failed_count": 2,
  "errors": [
    {"row": 3, "message": "ISBN重复"},
    {"row": 5, "message": "缺少必需字段：书名"}
  ]
}
```

### 6.3 分类接口
```
GET /api/categories/          # 分类列表（树形结构）
POST /api/categories/         # 创建分类
GET /api/categories/{id}/     # 分类详情
PUT /api/categories/{id}/     # 更新分类
DELETE /api/categories/{id}/  # 删除分类
```

### 6.4 推荐接口

#### 热门推荐
```
GET /api/recommendations/hot/
参数: limit (默认6)
响应:
[
  {
    "id": 1,
    "title": "活着",
    "author": "余华",
    "cover": "http://example.com/media/covers/1.jpg",
    "borrow_count": 120
  }
]
```

#### 新书推荐
```
GET /api/recommendations/new/
参数: limit (默认6)
响应: 同热门推荐格式
```

#### 相关推荐
```
GET /api/recommendations/related/
参数: book_id (必需)
响应: 同热门推荐格式
```

### 6.5 数据统计接口

#### 核心统计数据
```
GET /api/dashboard/stats/
请求头: Authorization: Bearer {token}
响应:
{
  "total_books": 1000,
  "total_categories": 15,
  "today_visits": 256,
  "total_borrows": 3420,
  "active_borrows": 45,
  "new_books_7days": 15
}
```

#### 访问趋势
```
GET /api/dashboard/trends/
参数: days (默认7)
请求头: Authorization: Bearer {token}
响应:
[
  {"date": "2025-10-25", "visits": 100, "borrows": 20},
  {"date": "2025-10-26", "visits": 120, "borrows": 25},
  ...
]
```

#### 热门图书排行
```
GET /api/dashboard/hot-books/
参数: limit (默认10)
请求头: Authorization: Bearer {token}
响应:
[
  {
    "id": 1,
    "title": "活着",
    "author": "余华",
    "borrow_count": 120
  }
]
```

### 6.6 借阅管理接口
```
GET /api/borrows/             # 借阅记录列表
POST /api/borrows/            # 创建借阅记录
PUT /api/borrows/{id}/return/ # 归还图书
```

### 6.7 系统设置接口
```
GET /api/settings/config/     # 获取图书馆配置
PUT /api/settings/config/     # 更新图书馆配置
POST /api/settings/test-ai/   # 测试AI连接
```

#### 测试AI连接
```
POST /api/settings/test-ai/
请求头: Authorization: Bearer {token}
请求体:
{
  "api_key": "sk-xxx",
  "model": "gpt-3.5-turbo"
}

响应: 200 OK
{
  "success": true,
  "message": "AI连接成功！",
  "test_response": "你好，我是AI助手..."
}

错误响应: 400 Bad Request
{
  "success": false,
  "message": "API Key无效或额度不足"
}
```

### 6.8 AI问答接口
```
POST /api/ai/chat/
请求体:
{
  "question": "有什么推荐的文学类书籍？",
  "session_id": "uuid-xxx" // 可选，用于关联对话历史
}

响应:
{
  "answer": "根据馆藏，我为您推荐以下文学类书籍：...",
  "related_books": [
    {"id": 1, "title": "活着", "author": "余华"}
  ],
  "session_id": "uuid-xxx"
}
```

### 6.9 文件上传接口
```
POST /api/uploads/cover/
请求头: 
  Authorization: Bearer {token}
  Content-Type: multipart/form-data
请求体: file (图片文件)
响应:
{
  "url": "http://example.com/media/covers/xxx.jpg"
}
```

## 7. 业务逻辑说明

### 7.1 借阅功能说明
- **实现方式**：仅作为展示功能，不实现用户注册/登录
- **前端行为**：点击"立即借阅"按钮显示图书馆联系方式（电话、地址、开放时间）
- **后台管理**：管理员手动录入借阅记录，用于统计借阅次数和库存管理
- **库存逻辑**：
  - 创建借阅记录时：`stock_available -= 1`
  - 归还图书时：`stock_available += 1`
  - `status = 'available' if stock_available > 0 else 'unavailable'`

### 7.2 AI问答实现方案

#### 基础架构
- **AI服务**：使用OpenAI API（GPT-3.5-turbo）
- **配置要求**：需在`.env`中配置`OPENAI_API_KEY`

#### RAG（检索增强生成）流程

**步骤1：关键词提取**
```python
# 从用户问题中提取关键词
def extract_keywords(question):
    # 使用正则或简单分词提取可能的书名、作者、分类
    # 例如："推荐文学类书籍" -> ["文学"]
    #      "有《活着》这本书吗" -> ["活着"]
    pass
```

**步骤2：数据库检索**
```python
# 根据关键词在数据库中搜索相关图书
def search_books_context(keywords):
    books = Book.objects.filter(
        Q(title__icontains=keywords) |
        Q(author__icontains=keywords) |
        Q(category__name__icontains=keywords)
    )[:5]  # 限制返回5本相关图书
    
    # 构建上下文信息
    context = "当前馆藏相关图书：\n"
    for book in books:
        context += f"- 《{book.title}》，作者：{book.author}，"
        context += f"分类：{book.category.name}，"
        context += f"状态：{'可借' if book.status == 'available' else '已借出'}\n"
    
    return context, list(books)
```

**步骤3：构建完整提示词**
```python
# 组合系统信息 + 检索上下文 + 用户问题
def build_prompt(question, library_config):
    # 获取系统基础信息
    total_books = Book.objects.count()
    categories = Category.objects.values_list('name', flat=True)
    
    # 提取关键词并检索
    keywords = extract_keywords(question)
    books_context, related_books = search_books_context(keywords)
    
    # 构建系统提示词
    system_prompt = f"""
你是{library_config.name}的智能图书馆助手。

【馆藏概况】
- 图书总数：{total_books}本
- 主要分类：{', '.join(categories)}

【联系信息】
- 电话：{library_config.contact_phone}
- 地址：{library_config.address}
- 开放时间：{library_config.opening_hours}

【检索到的相关图书】
{books_context}

【回答要求】
1. 优先推荐上述检索到的馆藏图书
2. 提供图书的准确信息（书名、作者、借阅状态）
3. 如需借阅，告知用户联系方式
4. 语气亲切友好，简洁明了
    """
    
    return system_prompt, related_books
```

**步骤4：调用AI API**
```python
import openai

def get_ai_response(question, library_config):
    system_prompt, related_books = build_prompt(question, library_config)
    
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0.7,
        max_tokens=500
    )
    
    answer = response.choices[0].message.content
    
    return {
        "answer": answer,
        "related_books": [
            {"id": b.id, "title": b.title, "author": b.author}
            for b in related_books
        ]
    }
```

#### 完整处理流程示例

**用户问题1**："有什么推荐的文学类书籍？"
1. 提取关键词：`["文学"]`
2. 数据库检索：查询 `category.name = "文学"` 的图书前5本
3. 构建上下文：
   ```
   当前馆藏相关图书：
   - 《活着》，作者：余华，分类：文学，状态：可借
   - 《平凡的世界》，作者：路遥，分类：文学，状态：可借
   ...
   ```
4. AI回答："根据您的需求，我为您推荐以下文学类书籍：《活着》是余华的代表作..."
5. 返回：`answer` + `related_books` 数组

**用户问题2**："有《活着》这本书吗？"
1. 提取关键词：`["活着"]`
2. 数据库检索：精确查询 `title__icontains="活着"`
3. 构建上下文：
   ```
   当前馆藏相关图书：
   - 《活着》，作者：余华，分类：文学，状态：可借
   ```
4. AI回答："有的！《活着》目前可以借阅。这是余华的经典作品..."
5. 返回：包含《活着》详细信息

**用户问题3**："怎么借书？"
1. 提取关键词：无图书相关
2. 数据库检索：返回空
3. 构建上下文：仅包含联系信息
4. AI回答："借书很简单！您可以...[联系方式]..."
5. 返回：仅answer，related_books为空

#### 优化策略

**缓存机制**：
- 常见问题（如"开放时间"）缓存答案，减少API调用
- 馆藏概况信息缓存1小时

**智能匹配**：
- 使用模糊匹配处理输入错误（如"平凡世界" -> "平凡的世界"）
- 支持拼音搜索（可选）

**对话历史**：
- 保存session_id关联的对话，支持上下文连续问答
- 例如：Q1"推荐文学书" -> Q2"第一本的作者是谁？"（需要记住Q1推荐的书）

### 7.3 CSV导入规范

**CSV文件格式**：
```csv
书名,作者,ISBN,出版社,出版年份,分类,库存数量,简介
活着,余华,9787506365437,作家出版社,2012,文学,5,"余华代表作..."
平凡的世界,路遥,9787530216791,北京十月文艺出版社,2013,文学,3,"描述..."
```

**字段说明**：
- 必需字段：书名、作者、ISBN
- 可选字段：出版社、出版年份、分类、库存数量、简介
- 分类处理：如果分类不存在，自动创建
- 库存默认值：未指定时默认为1

**错误处理**：
- ISBN重复：跳过该行，记录错误
- 必需字段缺失：跳过该行，记录错误
- 出版年份格式错误：跳过该行，记录错误

### 7.4 推荐算法逻辑

**热门推荐**：
- 按`borrow_count`降序排序
- 限制返回6本

**新书推荐**：
- 按`created_at`降序排序
- 限制返回6本

**相关推荐**：
- 同分类图书
- 排除当前图书
- 按`borrow_count`降序排序
- 限制返回6本

### 7.5 访问统计逻辑

**统计方式**：通过中间件自动记录
- 每次请求创建一条`VisitLog`记录
- 记录页面路径、IP、访问时间
- 仅统计读者网站页面（排除API请求）

**数据聚合**：
- 按日期分组统计访问量
- 缓存24小时，减少数据库查询

### 7.6 AI配置管理逻辑

#### 配置存储
- AI配置存储在`LibraryConfig`模型中，而非.env文件
- API Key存储时需要加密（使用Django的`encrypt`功能）
- 仅管理员可查看和修改

#### 配置读取
```python
# 在AI服务中动态读取配置
def get_ai_config():
    config = LibraryConfig.objects.first()
    if not config or not config.ai_enabled:
        raise Exception("AI功能未启用")
    if not config.openai_api_key:
        raise Exception("未配置OpenAI API Key")
    return {
        'api_key': decrypt(config.openai_api_key),
        'model': config.openai_model,
        'temperature': config.ai_temperature
    }
```

#### 测试连接逻辑
```python
# apps/settings/utils.py
import openai

def test_ai_connection(api_key, model='gpt-3.5-turbo'):
    """测试OpenAI API连接"""
    try:
        openai.api_key = api_key
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": "你好"}],
            max_tokens=10
        )
        return {
            'success': True,
            'message': 'AI连接成功！',
            'test_response': response.choices[0].message.content
        }
    except openai.error.AuthenticationError:
        return {'success': False, 'message': 'API Key无效'}
    except openai.error.RateLimitError:
        return {'success': False, 'message': 'API额度不足'}
    except Exception as e:
        return {'success': False, 'message': f'连接失败：{str(e)}'}
```

#### 前端配置流程
1. 管理员进入“系统设置”页面
2. 在“AI配置”区块：
   - 开启“启用AI问答”开关
   - 输入OpenAI API Key
   - 选择模型（默认gpt-3.5-turbo）
   - 调整温度参数（默认0.7）
3. 点击“测试连接”按钮
4. 测试成功后点击“保存”
5. 配置立即生效，读者网站的AI问答功能可用

#### 安全考虑
- API Key在前端以密码框形式显示（type="password"）
- API Key返回前端时部分隐藏（如：`sk-***********abc`）
- 仅HTTPS环境下可配置（生产环境）
- 每次修改需要管理员身份验证

## 8. 内容规范
**文案风格**：✔️ 亲切友好 + 简洁直接
**多媒体要求**：✔️ 需要图片占位 + 需要图标规范

## 9. 约束条件
**必须包含**：CSV数据导入功能、响应式设计、RESTful API设计
**必须避免**：硬编码图书数据、复杂的自定义样式
**特殊要求**：所有图书馆使用同一套UI，仅通过数据区分

## 10. 输出要求
**期望输出格式**：✔️ 完整代码
**文件结构预期**：需要包含完整的Django项目结构和Vue前端项目结构

## 11. 项目文件结构
```library-system/                    # 项目根目录
├── backend/                       # Django后端
│   ├── config/                   # 项目配置
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py               # WSGI入口
│   │   └── asgi.py               # ASGI入口(可选)
│   ├── apps/
│   │   ├── __init__.py
│   │   ├── accounts/             # 用户认证
│   │   │   ├── __init__.py
│   │   │   ├── models.py
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   ├── urls.py
│   │   │   ├── permissions.py    # 权限控制
│   │   │   ├── admin.py
│   │   │   └── tests.py
│   │   ├── books/                # 图书管理
│   │   │   ├── __init__.py
│   │   │   ├── models.py
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   ├── urls.py
│   │   │   ├── filters.py        # 搜索筛选
│   │   │   ├── pagination.py     # 分页配置
│   │   │   ├── admin.py
│   │   │   ├── utils.py          # CSV解析工具
│   │   │   ├── tests.py
│   │   │   └── management/
│   │   │       └── commands/
│   │   │           └── import_books.py  # CSV导入命令
│   │   ├── categories/           # 分类管理
│   │   │   ├── __init__.py
│   │   │   ├── models.py         # Category模型
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   ├── urls.py
│   │   │   ├── admin.py
│   │   │   └── tests.py
│   │   ├── borrowing/            # 借阅管理
│   │   │   ├── __init__.py
│   │   │   ├── models.py         # BorrowRecord模型
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   ├── urls.py
│   │   │   ├── admin.py
│   │   │   └── tests.py
│   │   ├── analytics/            # 数据统计
│   │   │   ├── __init__.py
│   │   │   ├── models.py         # VisitLog/Statistics模型
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   ├── urls.py
│   │   │   ├── services.py       # 统计计算逻辑
│   │   │   └── tests.py
│   │   ├── dashboard/            # 数据大屏
│   │   │   ├── __init__.py
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   ├── urls.py
│   │   │   └── services.py       # 汇总数据逻辑
│   │   ├── recommendations/      # 推荐系统
│   │   │   ├── __init__.py
│   │   │   ├── services.py       # 推荐算法
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   └── urls.py
│   │   ├── settings/             # 系统设置
│   │   │   ├── __init__.py
│   │   │   ├── models.py         # LibraryConfig模型
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   ├── urls.py
│   │   │   ├── utils.py          # AI连接测试工具
│   │   │   ├── admin.py
│   │   │   └── tests.py
│   │   ├── uploads/              # 文件上传
│   │   │   ├── __init__.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   ├── validators.py     # 文件验证
│   │   │   └── tests.py
│   │   └── ai/                   # AI问答
│   │       ├── __init__.py
│   │       ├── models.py         # ChatHistory模型
│   │       ├── views.py
│   │       ├── serializers.py
│   │       ├── urls.py
│   │       ├── services.py       # AI服务逻辑（OpenAI调用）
│   │       ├── rag.py            # RAG检索逻辑（关键词提取+数据库检索）
│   │       └── tests.py
│   ├── middleware/               # 中间件
│   │   ├── __init__.py
│   │   ├── analytics.py          # 访问统计中间件
│   │   └── cors.py               # CORS配置
│   ├── utils/                    # 通用工具
│   │   ├── __init__.py
│   │   ├── validators.py         # 通用验证器
│   │   ├── exceptions.py         # 自定义异常
│   │   └── pagination.py         # 通用分页
│   ├── static/                   # 静态文件收集目录
│   ├── media/                    # 用户上传文件
│   │   ├── covers/               # 图书封面
│   │   ├── logos/                # 图书馆logo
│   │   └── csv/                  # CSV临时文件
│   ├── logs/                     # 日志文件
│   ├── requirements.txt
│   ├── manage.py
│   └── .env.example
├── frontend/                     # 前端项目
│   ├── admin/                    # 后台管理系统
│   │   ├── src/
│   │   │   ├── assets/
│   │   │   │   └── styles/
│   │   │   │       └── admin.scss
│   │   │   ├── components/
│   │   │   │   ├── layout/
│   │   │   │   │   ├── AdminLayout.vue
│   │   │   │   │   └── SidebarMenu.vue
│   │   │   │   ├── data/
│   │   │   │   │   ├── DataCard.vue
│   │   │   │   │   └── StatisticsChart.vue
│   │   │   │   └── forms/
│   │   │   │       └── BookForm.vue
│   │   │   ├── views/
│   │   │   │   ├── Dashboard.vue
│   │   │   │   ├── BookManagement.vue
│   │   │   │   ├── BookImport.vue
│   │   │   │   └── Settings.vue
│   │   │   ├── stores/
│   │   │   │   ├── auth.js
│   │   │   │   └── books.js
│   │   │   ├── api/
│   │   │   │   ├── auth.js
│   │   │   │   ├── books.js
│   │   │   │   └── dashboard.js
│   │   │   ├── router/
│   │   │   │   └── index.js
│   │   │   ├── App.vue
│   │   │   └── main.js
│   │   ├── public/                   # 静态资源
│   │   │   ├── favicon.ico
│   │   │   └── logo.png
│   │   ├── index.html                # 入口HTML
│   │   ├── .env                      # 环境变量
│   │   ├── package.json
│   │   └── vite.config.js
│   ├── reader/                   # 读者网站
│   │   ├── src/
│   │   │   ├── assets/
│   │   │   │   └── styles/
│   │   │   │       └── reader.scss
│   │   │   ├── components/
│   │   │   │   ├── layout/
│   │   │   │   │   ├── Header.vue
│   │   │   │   │   └── Footer.vue
│   │   │   │   ├── books/
│   │   │   │   │   ├── BookCard.vue
│   │   │   │   │   └── SearchBox.vue
│   │   │   │   └── ai/
│   │   │   │       └── ChatBubble.vue
│   │   │   ├── views/
│   │   │   │   ├── Home.vue
│   │   │   │   ├── SearchResults.vue
│   │   │   │   ├── BookDetail.vue
│   │   │   │   └── AiAssistant.vue
│   │   │   ├── stores/
│   │   │   │   ├── books.js
│   │   │   │   └── ai.js             # AI问答状态管理
│   │   │   ├── api/
│   │   │   │   ├── books.js
│   │   │   │   └── ai.js
│   │   │   ├── router/
│   │   │   │   └── index.js
│   │   │   ├── App.vue
│   │   │   └── main.js
│   │   ├── public/                   # 静态资源
│   │   │   ├── favicon.ico
│   │   │   └── logo.png
│   │   ├── index.html                # 入口HTML
│   │   ├── .env                      # 环境变量
│   │   ├── package.json
│   │   └── vite.config.js
├── database/                     # 数据库相关
│   └── init-data/
│       ├── sample-books.csv      # 示例数据
│       └── categories.json
├── docker/                       # 部署配置
│   ├── docker-compose.yml
│   └── nginx/
│       └── nginx.conf
├── README.md
└── .gitignore
```

## 12. 配置文件说明

### 12.1 后端环境变量 (.env)
```bash
# Django配置
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# 数据库
DATABASE_URL=sqlite:///db.sqlite3

# 跨域CORS
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://localhost:5174

# AI配置
OPENAI_API_KEY=your-openai-api-key
OPENAI_MODEL=gpt-3.5-turbo

# 文件上传
MEDIA_ROOT=media/
MEDIA_URL=/media/

# JWT配置
JWT_SECRET_KEY=your-jwt-secret-key
JWT_EXPIRATION_HOURS=24
```

### 12.2 前端环境变量 - 后台管理 (admin/.env)
```bash
VITE_API_BASE_URL=http://localhost:8000/api
VITE_MEDIA_URL=http://localhost:8000/media
```

### 12.3 前端环境变量 - 读者网站 (reader/.env)
```bash
VITE_API_BASE_URL=http://localhost:8000/api
VITE_MEDIA_URL=http://localhost:8000/media
```

### 12.4 后端依赖 (requirements.txt)
```txt
Django==4.2.7
djangorestframework==3.14.0
django-cors-headers==4.3.0
Pillow==10.1.0
pandas==2.1.3
openai==1.3.5
python-dotenv==1.0.0
djangorestframework-simplejwt==5.3.0
```

### 12.5 前端依赖 (package.json - 核心依赖)
```json
{
  "dependencies": {
    "vue": "^3.3.8",
    "vue-router": "^4.2.5",
    "pinia": "^2.1.7",
    "element-plus": "^2.4.3",
    "axios": "^1.6.2",
    "echarts": "^5.4.3"
  },
  "devDependencies": {
    "@vitejs/plugin-vue": "^4.5.0",
    "vite": "^5.0.4",
    "sass": "^1.69.5"
  }
}
```

## 13. 前端状态管理规范

### 13.1 Pinia Store 结构 - 图书管理 (stores/books.js)
```javascript
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import * as booksAPI from '@/api/books'

export const useBooksStore = defineStore('books', () => {
  // State
  const books = ref([])
  const total = ref(0)
  const loading = ref(false)
  const currentBook = ref(null)
  const filters = ref({
    search: '',
    category: null,
    status: '',
    ordering: '-created_at'
  })
  const pagination = ref({
    page: 1,
    page_size: 20
  })

  // Getters
  const availableBooks = computed(() => 
    books.value.filter(book => book.status === 'available')
  )

  // Actions
  async function fetchBooks() {
    loading.value = true
    try {
      const params = { ...filters.value, ...pagination.value }
      const response = await booksAPI.getBooks(params)
      books.value = response.results
      total.value = response.count
    } finally {
      loading.value = false
    }
  }

  async function fetchBookDetail(id) {
    loading.value = true
    try {
      currentBook.value = await booksAPI.getBookDetail(id)
    } finally {
      loading.value = false
    }
  }

  async function createBook(data) {
    const book = await booksAPI.createBook(data)
    books.value.unshift(book)
    total.value++
    return book
  }

  async function updateBook(id, data) {
    const book = await booksAPI.updateBook(id, data)
    const index = books.value.findIndex(b => b.id === id)
    if (index !== -1) books.value[index] = book
    return book
  }

  async function deleteBook(id) {
    await booksAPI.deleteBook(id)
    books.value = books.value.filter(b => b.id !== id)
    total.value--
  }

  return {
    books,
    total,
    loading,
    currentBook,
    filters,
    pagination,
    availableBooks,
    fetchBooks,
    fetchBookDetail,
    createBook,
    updateBook,
    deleteBook
  }
})
```

### 13.2 API封装规范 (api/books.js)
```javascript
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器 - 添加Token
apiClient.interceptors.request.use(config => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// 响应拦截器 - 处理错误
apiClient.interceptors.response.use(
  response => response.data,
  error => {
    if (error.response?.status === 401) {
      // Token过期，跳转登录
      localStorage.removeItem('access_token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const getBooks = (params) => apiClient.get('/books/', { params })
export const getBookDetail = (id) => apiClient.get(`/books/${id}/`)
export const createBook = (data) => apiClient.post('/books/', data)
export const updateBook = (id, data) => apiClient.put(`/books/${id}/`, data)
export const deleteBook = (id) => apiClient.delete(`/books/${id}/`)
export const importBooks = (file) => {
  const formData = new FormData()
  formData.append('file', file)
  return apiClient.post('/books/import/', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}
```

## 14. 启动说明

### 14.1 后端启动
```bash
# 安装依赖
cd backend
pip install -r requirements.txt

# 运行数据库迁移
python manage.py makemigrations
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# 导入示例数据（可选）
python manage.py import_books ../database/init-data/sample-books.csv

# 启动开发服务器
python manage.py runserver
```

### 14.2 前端启动 - 后台管理
```bash
cd frontend/admin
npm install
npm run dev
# 访问: http://localhost:5173
```

### 14.3 前端启动 - 读者网站
```bash
cd frontend/reader
npm install
npm run dev
# 访问: http://localhost:5174
```
