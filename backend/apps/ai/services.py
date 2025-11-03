from openai import OpenAI
from .rag import build_prompt
from apps.settings.models import LibraryConfig


def get_ai_response(question, session_id=None):
    """获取AI回答"""
    # 获取图书馆配置
    try:
        library_config = LibraryConfig.objects.get(id=1)
    except LibraryConfig.DoesNotExist:
        return {
            'answer': '系统配置未完成，请联系管理员',
            'related_books': []
        }
    
    # 检查AI功能是否启用
    if not library_config.ai_enabled or not library_config.openai_api_key:
        return {
            'answer': 'AI问答功能暂未启用，请联系图书馆管理员',
            'related_books': []
        }
    
    try:
        # 构建提示词
        system_prompt, related_books = build_prompt(question, library_config)
        
        # 调用OpenAI API
        client = OpenAI(api_key=library_config.openai_api_key)
        response = client.chat.completions.create(
            model=library_config.openai_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            temperature=library_config.ai_temperature,
            max_tokens=500
        )
        
        answer = response.choices[0].message.content
        
        # 保存对话历史
        if session_id:
            from .models import ChatHistory
            ChatHistory.objects.create(
                session_id=session_id,
                question=question,
                answer=answer
            )
        
        return {
            'answer': answer,
            'related_books': [
                {'id': b.id, 'title': b.title, 'author': b.author}
                for b in related_books
            ]
        }
        
    except Exception as e:
        return {
            'answer': f'抱歉，AI服务暂时不可用：{str(e)}',
            'related_books': []
        }
