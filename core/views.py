from django.shortcuts import render
from courses.models import Course


def landing(request):
    courses = Course.objects.all().order_by('-created_at')[:6]
    categories = []
    try:
        from courses.models import Category
        categories = Category.objects.all()[:8]
    except Exception:
        categories = []
    return render(request, 'core/landing.html', {
        'courses': courses,
        'categories': categories,
    })

