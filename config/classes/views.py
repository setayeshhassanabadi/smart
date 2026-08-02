from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import *

@login_required
def student_schedule(request):

    student = Student.objects.get(phone=request.user.phone)

    print(student.id)
    print(student.full_name)

    classes = Class.objects.filter(
        students__id=student.id,
        is_active=True
    ).distinct()

    print(classes)

    return render(request, "classes/schedule.html", {
        "classes": classes
    })