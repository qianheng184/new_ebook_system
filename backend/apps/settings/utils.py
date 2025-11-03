from openai import OpenAI
from openai import AuthenticationError, RateLimitError


def test_ai_connection(api_key, model='gpt-3.5-turbo'):
    """测试OpenAI API连接（兼容openai>=1.x客户端）"""
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "你好"}],
            max_tokens=10
        )
        return {
            'success': True,
            'message': 'AI连接成功！',
            'test_response': response.choices[0].message.content
        }
    except AuthenticationError:
        return {'success': False, 'message': 'API Key无效'}
    except RateLimitError:
        return {'success': False, 'message': 'API额度不足'}
    except Exception as e:
        return {'success': False, 'message': f'连接失败：{str(e)}'}
