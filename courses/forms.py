from django import forms
from .models import Course, Module


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'storyline', 'is_premium', 'price_amount']


class ModuleForm(forms.ModelForm):
    class Meta:
        model = Module
        fields = ['course', 'title', 'description', 'youtube_video_id', 'order']

