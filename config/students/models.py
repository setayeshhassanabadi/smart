from django.db import models
from django.conf import settings
from accounts.models import MyUser


class Student(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=11)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
    
class Exam(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()

    image = models.ImageField(
        upload_to="exams/",
        blank=True,
        null=True
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="exams"
    )
    def __str__(self):
        return self.title  
    

class ExamAnswer(models.Model):
    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    answer = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.exam.title}"    


class Homework(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateField()

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,   # 👈 نه MyUser مستقیم
        on_delete=models.CASCADE,
        related_name="homeworks"
    )

    def __str__(self):
        return self.title
    


class Payment(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="payments"
    )
    total_fee = models.PositiveIntegerField()
    paid_amount = models.PositiveIntegerField()
    date = models.DateField(auto_now_add=True)

    @property
    def remaining(self):
        return self.total_fee - self.paid_amount

    def __str__(self):
        return f"{self.student} - {self.remaining}"    
    


class Receipt(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    image = models.ImageField(upload_to="receipts/")

    created_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "در انتظار بررسی"),
            ("accepted", "تایید شده"),
            ("rejected", "رد شده"),
        ],
        default="pending"
    )

    def __str__(self):
        return self.student.username    
    




class Grade(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="grades"
    )

    subject = models.CharField(max_length=100, verbose_name="درس")

    score = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        verbose_name="نمره"
    )

    description = models.TextField(
        blank=True,
        verbose_name="توضیحات"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.subject}"    