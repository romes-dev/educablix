from django.conf import settings
from django.db import models
from django.utils import timezone
from courses.models import Module


class Challenge(models.Model):
    LANGUAGE_CHOICES = (
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
    )
    module = models.OneToOneField(Module, on_delete=models.CASCADE, related_name='challenge')
    language = models.CharField(max_length=20, choices=LANGUAGE_CHOICES, default='python')
    prompt_pt_br = models.TextField()
    starter_code = models.TextField(blank=True)
    solution_explanation = models.TextField(blank=True)

    def __str__(self):
        return f"Desafio: {self.module}"


class Submission(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name='submissions')
    code = models.TextField()
    is_correct = models.BooleanField(default=False)
    feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

