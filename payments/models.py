from django.conf import settings
from django.db import models
from django.utils import timezone
from courses.models import Course, Enrollment, Progress, Module


class Payment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        PAID = 'paid', 'Paid'
        FAILED = 'failed', 'Failed'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    reference = models.CharField(max_length=128, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def mark_paid(self):
        self.status = self.Status.PAID
        self.save(update_fields=['status'])
        # Enroll user and unlock first module
        enrollment, _ = Enrollment.objects.get_or_create(user=self.user, course=self.course)
        first = Module.objects.filter(course=self.course).order_by('order').first()
        if first:
            Progress.objects.get_or_create(enrollment=enrollment, module=first, defaults={'status': Progress.Status.UNLOCKED})

