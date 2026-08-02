from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Payment
from students.models import Student

@login_required
def student_payments(request):

    student = Student.objects.filter(phone=request.user.phone).first()

    if student:
        payments = Payment.objects.filter(student=student)
    else:
        payments = []

    return render(request, "finance/payments.html", {
        "payments": payments
    })