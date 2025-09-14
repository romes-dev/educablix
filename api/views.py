from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404
from challenges.models import Challenge
from challenges.services.evaluator import OpenAIEvaluator


@login_required
def hint(request, challenge_id):
    if request.method != 'GET':
        return HttpResponseBadRequest('Invalid method')
    challenge = get_object_or_404(Challenge, id=challenge_id)
    evaluator = OpenAIEvaluator()
    # For hint, send empty code plus prompt to get general suggestion
    result = evaluator.evaluate(code='', prompt=challenge.prompt_pt_br, language=challenge.language)
    return JsonResponse({'hint': result.get('hint', 'Pense em como dividir o problema em passos.')} )


@login_required
def test_code(request, challenge_id):
    if request.method != 'POST':
        return HttpResponseBadRequest('Invalid method')
    challenge = get_object_or_404(Challenge, id=challenge_id)
    try:
        import json
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except Exception:
        payload = {}
    code = payload.get('code', '')
    evaluator = OpenAIEvaluator()
    result = evaluator.evaluate(code=code, prompt=challenge.prompt_pt_br, language=challenge.language)
    return JsonResponse({
        'is_correct': bool(result.get('is_correct')),
        'feedback': result.get('feedback') or '',
    })
