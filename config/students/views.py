from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import *
from django.contrib.auth.decorators import login_required
from attendance.models import Attendance
from classes.models import Class



def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {
        'students': students
    })


@login_required
def student_home(request):
    return render(request, "students/student_home.html")

def homeworks(request):
    homeworks = Homework.objects.filter(student=request.user)
    return render(request, "students/homeworks.html", {
        "homeworks": homeworks
    })

@login_required
def student_payments(request):
    student = request.user.student
    payments = Payment.objects.filter(student=student)

    return render(request, "students/payments.html", {
        "payments": payments
    })

@login_required
def receipts(request):

    if request.method == "POST":

        Receipt.objects.create(
            student=request.user,
            image=request.FILES["image"]
        )

        return redirect("students:receipts")

    return render(request, "students/receipts.html")

@login_required
def grades(request):

    grades = Grade.objects.filter(student=request.user)

    return render(request, "students/grades.html", {
        "grades": grades
    })

@login_required
def attendance(request):

    attendances = Attendance.objects.filter(
    class_obj__students=request.user
).order_by("-date")

    return render(
        request,
        "students/attendance.html",
        {
            "attendances": attendances
        }
    )

@login_required
def schedule(request):

    classes = Class.objects.filter(
        students=request.user,
        is_active=True
    ).order_by("start_time")

    return render(
        request,
        "students/schedule.html",
        {
            "classes": classes
        }
    )


@login_required
def exams(request):

    if request.method == "POST":

        exam_id = request.POST.get("exam_id")
        answer = request.POST.get("answer")

        ExamAnswer.objects.create(
            exam=Exam.objects.get(id=exam_id),
            student=request.user,
            answer=answer
        )

    exams = Exam.objects.filter(student=request.user)

    return render(request, "students/exams.html", {
        "exams": exams
    })