from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Attendance


@login_required
def student_attendance(request):
    
    
    attendances = Attendance.objects.all().order_by("-date")

    return render(request,"attendance/attendance.html",
        {
            "attendances": attendances
        }
    )