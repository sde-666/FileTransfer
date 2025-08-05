from django.db import models
import uuid

def user_directory_path(instance, filename):
    return f"uploads/{instance.code}/{filename}"

class FileShare(models.Model):
    code = models.CharField(max_length=8, unique=True, default=uuid.uuid4().hex[:8])
    file = models.FileField(upload_to=user_directory_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)
