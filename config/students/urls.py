from django.urls import path
from .views import *
app_name = 'students'

urlpatterns = [
    path('', student_list, name='list'),
   
    path("home/", student_home, name="home"),
    path("exams/", exams, name="exams"),
    path("homeworks/", homeworks, name="homeworks"),
    path("payments/", student_payments, name="payments"),
    path("receipts/", receipts, name="receipts"),
    path("grades/", grades, name="grades"),
    path( "attendance/",attendance, name="attendance"),
    path("schedule/", schedule, name="schedule"),  
    path("receipts/",receipts,name="receipts"),
    path("grades/",grades, name="grades"),
]