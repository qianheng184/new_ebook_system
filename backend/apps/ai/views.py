from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
import uuid

from .serializers import ChatSerializer
from .services import get_ai_response


@api_view(['POST'])
@permission_classes([AllowAny])
def chat(request):
    """AI对话"""
    serializer = ChatSerializer(data=request.data)
    
    if serializer.is_valid():
        question = serializer.validated_data['question']
        session_id = serializer.validated_data.get('session_id') or str(uuid.uuid4())
        
        # 获取AI回答
        result = get_ai_response(question, session_id)
        
        return Response({
            'answer': result['answer'],
            'related_books': result['related_books'],
            'session_id': session_id
        })
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)