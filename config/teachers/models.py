from django.db import models

class Teacher(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='teachers/', blank=True, null=True)
    specialty = models.CharField(max_length=100, blank=True)  # مثلا "مدرس Python و Django"
    bio = models.TextField(blank=True)  # همون متن توضیحات
    is_featured = models.BooleanField(default=False)  # برای معلم‌های برتر
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name