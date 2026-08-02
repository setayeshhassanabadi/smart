from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.hashers import make_password
from accounts.models import MyUser
from students.models import Student
from teachers.models import Teacher



def login_view(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        password = request.POST.get("password")

        user = authenticate(request, username=phone, password=password)

        if user is not None:
            login(request, user)

            if user.role == "student":
                return redirect("students:list")

            elif user.role == "teacher":
                return redirect("teachers:teacher_home")

            elif user.role == "admin":
                return redirect("/admin/")

        return render(request, "accounts/login.html", {
            "error": "شماره یا رمز عبور اشتباه است."
        })

    return render(request, "accounts/login.html")





def register_view(request):
    if request.method == "POST":

        full_name = request.POST.get("full_name")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        role = request.POST.get("role")

        # بررسی تکراری نبودن شماره
        if MyUser.objects.filter(phone=phone).exists():
            return render(request, "accounts/register.html", {
                "error": "این شماره موبایل قبلاً ثبت شده است."
            })

        # ساخت کاربر
        user = MyUser.objects.create_user(
            username=phone,
            phone=phone,
            password=password,
            role=role,
        )

        # اگر دانش‌آموز بود
        if role == "student":
            Student.objects.create(
                full_name=full_name,
                phone=phone,
            )

        # اگر معلم بود
        elif role == "teacher":
            Teacher.objects.create(
                full_name=full_name,
                phone=phone,
            )

        messages.success(request, "ثبت‌نام با موفقیت انجام شد.")
        return redirect("accounts:login")

    return render(request, "accounts/register.html")




@login_required
def student_dashboard(request):
    return render(request, "student.html")


@login_required
def teacher_dashboard(request):
    return render(request, "teacher.html")


@login_required
def admin_dashboard(request):
    return render(request, "Admin.html")    


def index(request):
    teachers = Teacher.objects.filter(
        is_featured=True,
        is_active=True
    )[:3]

    return render(request, "index.html", {
        "teachers": teachers
    })

def contact(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message"),
        )
        return redirect("accounts:contact")

    return render(request, "contact.html")



def about_learning(request):
    return render(request, "about_learning.html")



def python_course(request):
    return render(request, "python_course.html")


def html_course_view(request):
    return render(request, 'html_course.html')



def javascript_course_view(request):
    return render(request, 'javascript_course.html')



def django_course_view(request):
    return render(request, 'django_course.html')



def network_course_view(request):
    return render(request, 'network_course.html')


def cyber_security_course_view(request):
    return render(request, 'cyber_security_course.html')



def icdl_course(request):
    return render(request, 'icdl_course.html')


def accounting_course(request):
    return render(request, 'accounting_course.html')

