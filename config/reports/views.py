from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Report


def home(request):
    reports = Report.objects.all().order_by('-created_at')
    return render(request, 'reports/home.html', {'reports': reports})

def report_issue(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        issue_type = request.POST.get("issue_type")
        location = request.POST.get("location")
        image = request.FILES.get("image")

        Report.objects.create(
            title=title,
            description=description,
            issue_type=issue_type,
            location=location,
            image=image,
            status="pending"
        )

        
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            "reports",
            {
                "type": "send_notification",
                "message": "New report submitted!"
            }
        )

        messages.success(request, "Your issue has been reported successfully!")
        return redirect("home")

    return render(request, "reports/report.html")

