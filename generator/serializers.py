from rest_framework import serializers
from .models import MockupTask

class GenerateMockupSerializer(serializers.Serializer):
    text = serializers.CharField(max_length=500)
    font = serializers.CharField(max_length=100, required=False, default='arial')
    text_color = serializers.CharField(max_length=7, required=False, default='#000000')
    shirt_color = serializers.ListField(
        child=serializers.ChoiceField(choices=MockupTask.SHIRT_COLOR_CHOICES),
        required=False,
        default=['white', 'black', 'blue', 'yellow']
    )

class TaskStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = MockupTask
        fields = ['id', 'status', 'text', 'created_at']

class MockupResultSerializer(serializers.ModelSerializer):
    results = serializers.SerializerMethodField()
    
    class Meta:
        model = MockupTask
        fields = ['id', 'status', 'results']
    
    def get_results(self, obj):
        results = []
        request = self.context.get('request')
        
        for color in ['white', 'black', 'blue', 'yellow']:
            image_field = getattr(obj, f'image_{color}')
            if image_field:
                # اصلاح: استفاده از build_absolute_uri به جای build_absolute_url
                image_url = request.build_absolute_uri(image_field.url) if request else image_field.url
                results.append({
                    'image_url': image_url,
                    'created_at': obj.created_at
                })
        return results

class MockupHistorySerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    shirt_color = serializers.SerializerMethodField()
    
    class Meta:
        model = MockupTask
        fields = ['id', 'text', 'image_url', 'font', 'text_color', 'shirt_color', 'created_at']
    
    def get_image_url(self, obj):
        request = self.context.get('request')
        # اولین تصویر موجود را برگردان
        for color in ['white', 'black', 'blue', 'yellow']:
            image_field = getattr(obj, f'image_{color}')
            if image_field:
                # اصلاح: استفاده از build_absolute_uri
                return request.build_absolute_uri(image_field.url) if request else image_field.url
        return None
    
    def get_shirt_color(self, obj):
        return obj.shirt_colors[0] if obj.shirt_colors else 'white'