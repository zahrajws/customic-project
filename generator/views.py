from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import MockupTask
from .serializers import *
from .tasks import process_mockup_task

class MockupViewSet(viewsets.ViewSet):
    
    @action(detail=False, methods=['post'], url_path='generate')
    def generate_mockup(self, request):
        serializer = GenerateMockupSerializer(data=request.data)
        if serializer.is_valid():
            # ایجاد تسک جدید
            task = MockupTask.objects.create(
                text=serializer.validated_data['text'],
                font=serializer.validated_data.get('font', 'arial'),
                text_color=serializer.validated_data.get('text_color', '#000000'),
                shirt_colors=serializer.validated_data.get('shirt_color', ['white', 'black', 'blue', 'yellow'])
            )
            
            # اجرای تسک در Celery
            celery_task = process_mockup_task.delay(str(task.id))
            task.celery_task_id = celery_task.id
            task.save()
            
            return Response({
                "task_id": str(task.id),
                "status": "PENDING",
                "message": "ساخت تصویر آغاز شد"
            }, status=status.HTTP_202_ACCEPTED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def status(self, request, pk=None):
        task = get_object_or_404(MockupTask, id=pk)
        serializer = MockupResultSerializer(task, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def history(self, request):
        tasks = MockupTask.objects.all().order_by('-created_at')
        
        # Search - اگر می‌خواهی جستجو اضافه کنی
        search_text = request.query_params.get('search', None)
        if search_text:
            tasks = tasks.filter(text__icontains=search_text)
        
        # Pagination - اگر می‌خواهی صفحه‌بندی اضافه کنی
        paginator = PageNumberPagination()
        paginator.page_size = 10
        result_page = paginator.paginate_queryset(tasks, request)
        
        serializer = MockupHistorySerializer(result_page, many=True, context={'request': request})
        return paginator.get_paginated_response(serializer.data)