from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from courses.models import Course
from .models import Payment
from .services.pagseguro import PagSeguroService


@login_required
def checkout(request, pk):
    course = get_object_or_404(Course, pk=pk)
    payment = Payment.objects.create(user=request.user, course=course, amount=course.price_amount)
    service = PagSeguroService()
    url = service.create_checkout(payment)
    return redirect(url)


@login_required
def fake_gateway(request, payment_id):
    payment = get_object_or_404(Payment, id=payment_id)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'pay':
            payment.mark_paid()
            messages.success(request, 'Pagamento confirmado! Matrícula liberada.')
            return redirect('courses:course_detail', pk=payment.course.pk)
        else:
            payment.status = Payment.Status.FAILED
            payment.save(update_fields=['status'])
            messages.error(request, 'Pagamento falhou.')
            return redirect('courses:course_detail', pk=payment.course.pk)
    return render(request, 'payments/checkout.html', {'payment': payment})


def pagseguro_webhook(request):
    service = PagSeguroService()
    data = service.handle_webhook(request)
    if not data:
        return HttpResponse('invalid', status=400)
    ref = data.get('reference')
    status = data.get('status')
    try:
        payment = Payment.objects.get(reference=ref)
    except Payment.DoesNotExist:
        return HttpResponse('not found', status=404)
    if status == 'PAID':
        payment.mark_paid()
    return HttpResponse('ok')

