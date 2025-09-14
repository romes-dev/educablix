from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.db.models import Count
from .models import Course, Module, Enrollment, Progress


def course_list(request):
    courses = list(Course.objects.all().order_by('-created_at'))
    # student counts per course
    course_students = {row['course_id']: row['n'] for row in Enrollment.objects.values('course_id').annotate(n=Count('id'))}
    # progress per course for current user
    progress_map = {}
    if request.user.is_authenticated:
        enrollments = Enrollment.objects.filter(user=request.user, course__in=courses)
        for e in enrollments:
            total = Module.objects.filter(course=e.course).count() or 1
            completed = Progress.objects.filter(enrollment=e, status=Progress.Status.COMPLETED).count()
            percent = int((completed / total) * 100)
            progress_map[e.course_id] = percent
    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'course_students': course_students,
        'progress_map': progress_map,
    })


@login_required
def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    modules = list(course.modules.all())
    module_statuses = []
    if enrollment:
        pmap = {p.module_id: p for p in Progress.objects.filter(enrollment=enrollment, module__in=modules)}
        for m in modules:
            st = pmap.get(m.id).status if pmap.get(m.id) else Progress.Status.LOCKED
            module_statuses.append({'module': m, 'status': st})
    else:
        for m in modules:
            module_statuses.append({'module': m, 'status': Progress.Status.LOCKED})
    return render(request, 'courses/course_detail.html', {
        'course': course,
        'modules': modules,
        'enrollment': enrollment,
        'module_statuses': module_statuses,
    })


@login_required
def enroll(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if course.is_premium:
        return redirect('payments:checkout', pk=course.pk)
    Enrollment.objects.get_or_create(user=request.user, course=course)
    _ensure_progress_for_course(request.user, course)
    messages.success(request, 'Matrícula realizada!')
    return redirect('courses:course_detail', pk=course.pk)


@login_required
def module_detail(request, course_pk, module_order):
    course = get_object_or_404(Course, pk=course_pk)
    module = get_object_or_404(Module, course=course, order=module_order)
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    if not enrollment:
        return redirect('courses:enroll', pk=course.pk)
    progress = Progress.objects.filter(enrollment=enrollment, module=module).first()
    return render(request, 'courses/module_detail.html', {
        'course': course,
        'module': module,
        'progress': progress,
    })


def _ensure_progress_for_course(user, course):
    enrollment, _ = Enrollment.objects.get_or_create(user=user, course=course)
    modules = course.modules.all()
    for idx, m in enumerate(modules, start=1):
        status = Progress.Status.UNLOCKED if idx == 1 else Progress.Status.LOCKED
        Progress.objects.get_or_create(enrollment=enrollment, module=m, defaults={'status': status})
