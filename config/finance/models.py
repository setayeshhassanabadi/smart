from django.db import models
from django.core.exceptions import ValidationError
from students.models import Student
from classes.models import Class


class Payment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name="دانشجو")
    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE, verbose_name="کلاس")

    total_fee = models.PositiveIntegerField(verbose_name="شهریه کل")
    paid_amount = models.PositiveIntegerField(verbose_name="مبلغ پرداخت‌شده")

    date = models.DateField(auto_now_add=True, verbose_name="تاریخ")

    def clean(self):
        # جلوگیری از پرداخت بیشتر از شهریه
        if self.paid_amount > self.total_fee:
            raise ValidationError({
                'paid_amount': 'مبلغ پرداخت‌شده نمی‌تواند بیشتر از شهریه کل باشد.'
            })

    @property
    def remaining(self):
        return self.total_fee - self.paid_amount

    def __str__(self):
        return f"{self.student} - {self.class_obj}"