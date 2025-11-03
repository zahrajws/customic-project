from django.db import models
import uuid

class MockupTask(models.Model):
    # save information for every task that mockup create
    # possible situations for the task
    STATUS_PENDING = 'PENDING'
    STATUS_PROCESSING = 'PROCESSING'
    STATUS_COMPLETED = 'COMPLETED'
    STATUS_FAILED = 'FAILED'
    
    STATUS_CHOICES = [
        (STATUS_PENDING, 'در انتظار'),
        (STATUS_PROCESSING, 'در حال پردازش'),
        (STATUS_COMPLETED, 'تکمیل شده'),
        (STATUS_FAILED, 'ناموفق'),
    ]

    # colors of Tshirt
    SHIRT_COLOR_CHOICES = [
        ('white', 'سفید'),
        ('black', 'مشکی'),
        ('blue', 'آبی'),
        ('yellow', 'زرد'),
    ]

    # main fields
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    text = models.TextField(verbose_name='متن')
    font = models.CharField(max_length=100, default='arial', verbose_name='فونت')
    text_color = models.CharField(max_length=7, default='#000000', verbose_name='رنگ متن')
    shirt_colors = models.JSONField(default=list, verbose_name='رنگ های تیشرت')

    # status fields
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
        verbose_name='وضعیت'
    )
    
    celery_task_id = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name='شناسه تسک celery'
    )
    
    image_white = models.ImageField(upload_to='mockups/', null=True, blank=True,verbose_name='تصویر تیشرت سفید')
    image_black = models.ImageField(upload_to='mockups/', null=True, blank=True,verbose_name='تصویر تیشرت مشکی')
    image_blue = models.ImageField(upload_to='mockups/', null=True, blank=True,verbose_name='تصویر تیشرت آبی')
    image_yellow = models.ImageField(upload_to='mockups/', null=True, blank=True,verbose_name='تصویر تیشرت زرد')
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name='تاریخ تکمیل')
    
    
    class Meta:
        verbose_name = 'تسک موکاپ'
        verbose_name_plural = 'تسک های موکاپ'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.text} - {self.status}"
    
    