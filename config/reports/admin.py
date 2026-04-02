from django.contrib import admin
from .models import Report

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        channel_layer = get_channel_layer()

        message = f"Report '{obj.title}' is now {obj.status}"

        async_to_sync(channel_layer.group_send)(
            "notifications",
            {
                "type": "send_notification",
                "message": message
            }
        )
