from django.db import models
from django.conf import settings
from teachers.models import Teacher
from django.core.exceptions import ValidationError


class Class(models.Model):
    title = models.CharField(max_length=100)

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name="classes"
    )

    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="classes",
        limit_choices_to={"role": "student"},
        blank=True
    )

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    capacity = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        overlapping_classes = Class.objects.filter(
            teacher=self.teacher,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time
        ).exclude(id=self.id)

        if overlapping_classes.exists():
            raise ValidationError("این استاد در این بازه زمانی کلاس دیگری دارد.")

    def __str__(self):
        return self.title