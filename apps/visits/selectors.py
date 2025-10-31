from django.db.models import Q, QuerySet
from .models import Visit

def active_visits_qs() -> QuerySet[Visit]:
    return (Visit.objects
            .select_related('branch', 'checkpoint', 'purpose', 'agency')
            .filter(exit_time__isnull=True))

def search_active(query: str) -> QuerySet[Visit]:
    base = active_visits_qs()
    if not query:
        return base
    q = query.strip()
    return base.filter(
        Q(iin__icontains=q) |
        Q(car_plate__icontains=q) |
        Q(fio__icontains=q) |
        Q(ttn__icontains=q)
    )
