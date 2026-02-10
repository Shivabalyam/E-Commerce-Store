"""Context processors for the store app."""

from .models import Category


def categories(request):
    """
    Context processor that makes all categories available to templates.
    """
    return {
        'categories': Category.objects.all().order_by('name'),
    }
