from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from courses.models import Course, Module, Enrollment, Progress
from .models import Challenge, Submission
from .services.evaluator import OpenAIEvaluator
from core.services.gamification import award_on_completion, xp_to_level


@login_required
def challenge_detail(request, course_pk, module_order):
    course = get_object_or_404(Course, pk=course_pk)
    module = get_object_or_404(Module, course=course, order=module_order)
    challenge = get_object_or_404(Challenge, module=module)
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    if not enrollment:
        return redirect('courses:enroll', pk=course.pk)
    progress = Progress.objects.filter(enrollment=enrollment, module=module).first()

    feedback = None
    last_code = ''
    if request.method == 'POST':
        code = request.POST.get('code', '')
        last_code = code
        evaluator = OpenAIEvaluator()
        result = evaluator.evaluate(code=code, prompt=challenge.prompt_pt_br, language=challenge.language)
        is_correct = bool(result.get('is_correct'))
        feedback = result.get('feedback')
        Submission.objects.create(user=request.user, challenge=challenge, code=code, is_correct=is_correct, feedback=feedback or '')
        if is_correct:
            messages.success(request, 'Desafio concluído com sucesso! Avançando para o próximo módulo...')
            if progress:
                progress.status = Progress.Status.COMPLETED
                progress.save(update_fields=['status'])
                # XP/Streak awards
                award_info = award_on_completion(enrollment)
                if award_info.get('leveled_up'):
                    messages.success(request, f"Nível {award_info['new_level']} alcançado!", extra_tags='milestone')
                if award_info.get('awarded_badges'):
                    messages.success(request, 'Você ganhou uma nova conquista!', extra_tags='milestone')
            # Unlock next module
            next_module = Module.objects.filter(course=course, order=module.order + 1).first()
            if next_module:
                next_prog = Progress.objects.filter(enrollment=enrollment, module=next_module).first()
                if next_prog and next_prog.status == Progress.Status.LOCKED:
                    next_prog.status = Progress.Status.UNLOCKED
                    next_prog.save(update_fields=['status'])
                return redirect('courses:module_detail', course_pk=course.pk, module_order=next_module.order)
            return redirect('dashboards:student')
        else:
            messages.error(request, 'Ainda não está correto. Tente novamente!')

    return render(request, 'challenges/challenge_detail.html', {
        'course': course,
        'module': module,
        'challenge': challenge,
        'progress': progress,
        'feedback': feedback,
        'last_code': last_code or challenge.starter_code,
    })
