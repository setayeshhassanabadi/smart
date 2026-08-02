from django.db import models
from classes.models import Class

class Attendance(models.Model):
    STATUS_CHOICES = (
        ('held', 'برگزار شد'),
        ('canceled', 'لغو شد'),
        ('delayed', 'با تأخیر برگزار شد'),
    )

    class_obj = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name='attendances'
    )
    date = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.class_obj.title} - {self.date}"