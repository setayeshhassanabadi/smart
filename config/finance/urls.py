from django.urls import path
from . import views

app_name = "finance"

urlpatterns = [
    path("payments/", views.student_payments, name="payments"),
]