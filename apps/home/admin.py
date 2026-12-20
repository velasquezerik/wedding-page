from django.contrib import admin

from . import models

admin.site.register(models.Photo)
admin.site.register(models.Gallery)
admin.site.register(models.Video)
