from django.urls import path
from . import views

app_name = "teachers"

urlpatterns = [
    path("home/", views.teacher_home, name="teacher_home"),
    path("classes/", views.my_classes, name="my_classes"),
    path("students/", views.class_students, name="class_students"),
    path("add-exam/", views.add_exam, name="add_exam"),
    path("add-homework/", views.add_homework, name="add_homework"),
    path("add-grade/", views.add_grade, name="add_grade"),
    path("exam-answers/", views.exam_answers, name="exam_answers"),
    path("logout/", views.logout_view, name="logout"),



]