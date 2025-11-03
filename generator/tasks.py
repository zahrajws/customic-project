import os
from celery import shared_task
from django.conf import settings
from PIL import Image, ImageDraw, ImageFont
from .models import MockupTask
import logging

logger = logging.getLogger(__name__)


@shared_task(bind= True)
def process_mockup_task(self, task_id):
    
    # پردازش تصاویر موکاپ    
    try:
        logger.info(f"شروع پردازش تسک: {task_id}")
        
        # get object from database
        task_obj = MockupTask.objects.get(id=task_id)
        task_obj.status = MockupTask.STATUS_PROCESSING
        task_obj.save()
        
        # basic routes
        base_dir = settings.BASE_DIR
        
        # font and text settings 
        try:
            font_path = os.path.join(base_dir, 'fonts', 'arial.ttf')
            font_size = 40
            font = ImageFont.truetype(font_path, font_size)
        except:
            font = ImageFont.load_default()
            
        # RGB --> HEX
        text_color_hex = task_obj.text_color.lstrip('#')
        text_color_rgb = tuple(int(text_color_hex[i:i+2], 16) for i in (0 , 2 , 4))
        
        # Processing for each T-shirt color
        shirt_colors = task_obj.shirt_colors or ['white', 'black', 'blue', 'yellow']
        
        for color in shirt_colors:
            if color not in ['white', 'black', 'blue', 'yellow']:
                continue
            
            logger.info(f"در حال پردازش تیشرت {color} برای تسک {task_id}")
            
        # base image path
            base_image_path = os.path.join(base_dir, 'base_tshirts', f'tshirt_{color}.png')

            if not os.path.exists(base_image_path):
                logger.error(f"تصویر پایه پیدا نشد: {base_image_path}")
                continue
        
        
            try:
                # open the base image
                image = Image.open(base_image_path).convert('RGBA')
                draw = ImageDraw.Draw(image)
            
                # calculate text position
                bbox = draw.textbbox((0,0), task_obj.text, font=font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
                image_width, image_height = image.size
            
            
                # put text in center
                x = (image_width - text_width) / 2
                y = (image_height - text_height) / 2
            
                # text on image
                draw.text((x,y), task_obj.text , fill=text_color_rgb , font=font)
                
                # save the final image
                final_filename = f"tshirt_{color}_{task_id}.png"
                final_path = os.path.join(settings.MEDIA_ROOT,'mockups', final_filename)
                
                os.makedirs(os.path.dirname(final_path), exist_ok=True)
                
                image.save(final_path, 'PNG')
                
                field_name = f'image_{color}'
                setattr(task_obj, field_name, f'mockups/{final_filename}')
                
            except Exception as e:
                logger.error(f"خطا در پردازش تیشرت {color}: {str(e)}")
                continue
        
        
        task_obj.status = MockupTask.STATUS_COMPLETED
        task_obj.save()
    
        logger.info(f"پردازش تسک {task_id} با موفقیت انجام شد")
        return f"تسک {task_id} با موفقیت پردازش شد"

    except MockupTask.DoesNotExist:
        logger.error(f"تسک ب شناسه {task_id} پیدا نشد")
        raise
    except Exception as e:
        logger.error(f"خطا در پردازش {task_id}: {str(e)}")
        
        
        try:
            task_obj.status = MockupTask.STATUS_FAILED
            task_obj.save()
        except:
            pass
        
        raise self.retry(exc=e , countdown = 60 , max_retries=3)