from django.urls import path
from .views import *

app_name = "accounts"

urlpatterns = [
    path("login/", login_view, name="login"),
    path("register/", register_view, name="register"),
    path("student/", student_dashboard, name="student_dashboard"),
    path("teacher/", teacher_dashboard, name="teacher_dashboard"),
    path("admin/", admin_dashboard, name="admin_dashboard"),
    path("home/", index, name="index"),
    path("contact/", contact, name="contact"),
    path("about-learning/",about_learning, name="about_learning"),
    path("courses/python/",python_course,name="python_course"),
    path('html-css-course/',html_course_view, name='html_course'),
    path('javascript-course/',javascript_course_view, name='javascript_course'),
    path('django-course/', django_course_view, name='django_course'),
    path('network-course/',network_course_view, name='network_course'),
    path('cyber-security-course/', cyber_security_course_view, name='cyber_security_course'),
    path('icdl_course/', icdl_course, name='icdl_course'),
    path('accounting_course/', accounting_course, name='accounting_course'),
        








]
