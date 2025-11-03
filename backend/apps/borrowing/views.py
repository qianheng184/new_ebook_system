from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from datetime import datetime, timedelta

from .models import BorrowRecord
from .serializers import BorrowRecordSerializer


class BorrowRecordViewSet(viewsets.ModelViewSet):
    """借阅记录视图集"""
    
    queryset = BorrowRecord.objects.all()
    serializer_class = BorrowRecordSerializer
    
    def create(self, request, *args, **kwargs):
        """创建借阅记录"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # 设置应还日期（借阅后30天）
        borrow_date = datetime.now()
        due_date = borrow_date + timedelta(days=30)
        
        borrow_record = serializer.save(
            borrow_date=borrow_date,
            due_date=due_date
        )
        
        return Response(BorrowRecordSerializer(borrow_record).data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def return_book(self, request, pk=None):
        """归还图书"""
        borrow_record = self.get_object()
        
        if borrow_record.status == 'returned':
            return Response({'error': '图书已归还'}, status=status.HTTP_400_BAD_REQUEST)
        
        borrow_record.status = 'returned'
        borrow_record.return_date = datetime.now()
        borrow_record.save()
        
        return Response(BorrowRecordSerializer(borrow_record).data)