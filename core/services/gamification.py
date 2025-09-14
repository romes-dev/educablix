from datetime import date, timedelta
from accounts.models_badges import Badge, UserBadge
from courses.models import Enrollment


XP_PER_MODULE = 100


def xp_to_level(xp: int) -> int:
    # Simple curve: L1 at 0 XP, +1 level per 200 XP
    # You can replace with a quadratic curve if preferred
    return 1 + (xp // 200)


def next_level_xp(xp: int) -> int:
    lvl = xp_to_level(xp)
    next_threshold = (lvl) * 200
    return max(0, next_threshold - xp)


def award_on_completion(enrollment: Enrollment):
    today = date.today()
    old_xp = enrollment.xp
    old_level = xp_to_level(old_xp)
    # Update streak
    if enrollment.last_activity_date is None:
        enrollment.streak_count = 1
    else:
        if enrollment.last_activity_date == today:
            pass
        elif enrollment.last_activity_date == today - timedelta(days=1):
            enrollment.streak_count += 1
        else:
            enrollment.streak_count = 1
    enrollment.last_activity_date = today
    # XP
    enrollment.xp += XP_PER_MODULE
    enrollment.save(update_fields=['streak_count', 'last_activity_date', 'xp'])

    # Award badges
    ensure_default_badges()
    awarded = []
    if maybe_award(enrollment, 'primeiro-passo', lambda e: e.xp >= XP_PER_MODULE):
        awarded.append('primeiro-passo')
    if maybe_award(enrollment, 'streak-3', lambda e: e.streak_count >= 3):
        awarded.append('streak-3')
    if maybe_award(enrollment, 'xp-500', lambda e: e.xp >= 500):
        awarded.append('xp-500')

    new_level = xp_to_level(enrollment.xp)
    leveled_up = new_level > old_level

    return {
        'gained_xp': enrollment.xp - old_xp,
        'old_level': old_level,
        'new_level': new_level,
        'leveled_up': leveled_up,
        'awarded_badges': awarded,
    }


def maybe_award(enrollment: Enrollment, slug: str, condition):
    user = enrollment.user
    if not condition(enrollment):
        return False
    badge = Badge.objects.filter(slug=slug).first()
    if badge and not UserBadge.objects.filter(user=user, badge=badge).exists():
        UserBadge.objects.create(user=user, badge=badge)
        return True
    return False


def ensure_default_badges():
    defaults = [
        ('primeiro-passo', 'Primeiro Passo', 'fa-solid fa-flag-checkered', 'Conclua seu primeiro módulo.'),
        ('streak-3', 'Maratona 3 Dias', 'fa-solid fa-fire', 'Complete desafios por 3 dias seguidos.'),
        ('xp-500', 'Conquistador 500 XP', 'fa-solid fa-trophy', 'Alcance 500 XP.'),
    ]
    for slug, name, icon, desc in defaults:
        Badge.objects.get_or_create(slug=slug, defaults={'name': name, 'icon': icon, 'description': desc})
