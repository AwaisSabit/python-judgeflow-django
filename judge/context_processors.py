from django.conf import settings

from .models import is_teacher


def judge_context(request):
    return {
        'judgeflow_version': settings.JUDGEFLOW_VERSION,
        'user_is_teacher': is_teacher(getattr(request, 'user', None)),
    }
