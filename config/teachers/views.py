from django.contrib.auth.decorators import login_required
from django.shortcuts import render ,redirect
from classes.models import Class
from students.models import Student
from students.models import Exam
from accounts.models import MyUser
from students.models import Homework
from students.models import Grade
from students.models import ExamAnswer
from django.contrib.auth import logout
from .models import Teacher


@login_required
def teacher_home(request):
    return render(request, "teacher_home.html")



@login_required
def my_classes(request):
    classes = Class.objects.all()   # فعلاً همه کلاس‌ها
    return render(request, "teachers/my_classes.html", {
        "classes": classes
    })


@login_required
def class_students(request):
    students = Student.objects.all()

    return render(request, "teachers/class_students.html", {
        "students": students
    })


@login_required
def add_exam(request):
    if request.method == "POST":
        title = request.POST.get("title")
        date = request.POST.get("date")
        phone = request.POST.get("phone")
        image = request.FILES.get("image")

        try:
            student = MyUser.objects.get(phone=phone, role="student")

            Exam.objects.create(
                title=title,
                date=date,
                student=student,
                image=image
            )

            return redirect("teachers:add_exam")

        except MyUser.DoesNotExist:
            return render(request, "teachers/add_exam.html", {
                "error": "دانش‌آموزی با این شماره موبایل پیدا نشد."
            })

    return render(request, "teachers/add_exam.html")



@login_required
def add_homework(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        due_date = request.POST.get("due_date")
        phone = request.POST.get("phone")

        try:
            student = MyUser.objects.get(phone=phone, role="student")

            Homework.objects.create(
                title=title,
                description=description,
                due_date=due_date,
                student=student
            )

            return redirect("teachers:add_homework")

        except MyUser.DoesNotExist:
            return render(request, "teachers/add_homework.html", {
                "error": "دانش‌آموزی با این شماره موبایل پیدا نشد."
            })

    return render(request, "teachers/add_homework.html")

@login_required
def add_grade(request):
    if request.method == "POST":

        phone = request.POST.get("phone")
        lesson = request.POST.get("lesson")
        score = request.POST.get("score")

        try:
            student = MyUser.objects.get(
                phone=phone,
                role="student"
            )

            Grade.objects.create(
                student=student,
                subject=lesson,
                score=score
            )

            return redirect("teachers:add_grade")

        except MyUser.DoesNotExist:
            return render(
                request,
                "teachers/add_grade.html",
                {
                    "error": "دانش‌آموز پیدا نشد."
                }
            )

    return render(request, "teachers/add_grade.html")

@login_required
def exam_answers(request):
    answers = ExamAnswer.objects.all().order_by("-id")

    return render(request, "teachers/exam_answers.html", {
        "answers": answers
    })

def logout_view(request):
    logout(request)
    return redirect("/accounts/login/")




def home(request):
    top_teachers = Teacher.objects.filter(is_active=True, is_featured=True)[:3]
    return render(request, 'index.html', {'top_teachers': top_teachers})