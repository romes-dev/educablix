from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render
from challenges.models import Submission
from accounts.models_badges import UserBadge
from core.services.gamification import xp_to_level, next_level_xp
from courses.models import Course, Enrollment, Progress


@login_required
def student_dashboard(request):
    enrollments = Enrollment.objects.filter(user=request.user).select_related('course')
    cards = []
    for e in enrollments:
        items = e.progress_items.select_related('module').all()
        total = items.count() or 1
        completed = items.filter(status=Progress.Status.COMPLETED).count()
        percent = int((completed / total) * 100)
        cards.append({'enrollment': e, 'items': items, 'percent': percent})
    submissions = Submission.objects.filter(user=request.user).order_by('-created_at')[:10]
    total_xp = sum(e.xp for e in enrollments)
    best_streak = max([e.streak_count for e in enrollments], default=0)
    user_level = xp_to_level(total_xp)
    xp_to_next = next_level_xp(total_xp)
    badges = UserBadge.objects.filter(user=request.user).select_related('badge')
    return render(request, 'dashboards/student_dashboard.html', {
        'cards': cards,
        'submissions': submissions,
        'total_xp': total_xp,
        'best_streak': best_streak,
        'badges': badges,
        'user_level': user_level,
        'xp_to_next': xp_to_next,
    })


@login_required
def teacher_dashboard(request):
    courses = Course.objects.all().annotate(n_students=Count('enrollment'))
    return render(request, 'dashboards/teacher_dashboard.html', {
        'courses': courses,
    })
