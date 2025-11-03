import re
from apps.books.models import Book
from apps.categories.models import Category
from apps.settings.models import LibraryConfig


def extract_keywords(question):
    """从用户问题中提取关键词"""
    # 简单的关键词提取逻辑
    keywords = []
    
    # 提取书名（包含《》的文本）
    book_titles = re.findall(r'《([^》]+)》', question)
    keywords.extend(book_titles)
    
    # 提取可能的分类关键词
    categories = ['文学', '科技', '历史', '小说', '传记', '艺术', '教育', '儿童']
    for category in categories:
        if category in question:
            keywords.append(category)
    
    # 提取作者名（如果有"作者"关键词）
    if '作者' in question:
        # 简单的作者名提取逻辑
        author_pattern = r'作者[：:](\w+)'
        authors = re.findall(author_pattern, question)
        keywords.extend(authors)
    
    return keywords


def search_books_context(keywords):
    """根据关键词在数据库中搜索相关图书"""
    if not keywords:
        return "", []
    
    # 构建查询条件
    from django.db.models import Q
    
    query = Q()
    for keyword in keywords:
        query |= Q(title__icontains=keyword) | Q(author__icontains=keyword) | Q(category__name__icontains=keyword)
    
    books = Book.objects.filter(query)[:5]  # 限制返回5本相关图书
    
    # 构建上下文信息
    context = "当前馆藏相关图书：\n"
    for book in books:
        context += f"- 《{book.title}》，作者：{book.author}，"
        if book.category:
            context += f"分类：{book.category.name}，"
        context += f"状态：{'可借' if book.status == 'available' else '已借出'}\n"
    
    return context, list(books)


def build_prompt(question, library_config):
    """构建完整提示词"""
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