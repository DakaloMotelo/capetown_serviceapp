from django.db import models

class Report(models.Model):
    ISSUE_CHOICES = [
        ('water', 'Water'),
        ('electricity', 'Electricity'),
        ('road', 'Road'),
        ('waste', 'Waste'),
        ('other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    issue_type = models.CharField(max_length=50, choices=ISSUE_CHOICES)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    location = models.CharField(max_length=200)


    image = models.ImageField(upload_to='reports/', null=True, blank=True)


    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
