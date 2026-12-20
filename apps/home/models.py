import uuid

from django.core.validators import FileExtensionValidator
from django.db import models
from imagekit.models import ImageSpecField
from imagekit.processors import ResizeToFill

from .validators import validate_video_content


# Create your models here.
class Gallery(models.Model):
    title = models.CharField(null=True, blank=True, max_length=200)
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


class Photo(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    image = models.ImageField(upload_to='images', blank=True)
    image_resize = ImageSpecField(
                                source='image',
                                processors=[ResizeToFill(800, 600)],
                                format='JPEG', options={'quality': 60}
                                )


class Video(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(blank=True, max_length=200)
    file = models.FileField(
        upload_to='videos',
        validators=[FileExtensionValidator(['mp4', 'webm']), validate_video_content],
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['uploaded_at', 'id']

    def __str__(self):
        return self.title or self.file.name
