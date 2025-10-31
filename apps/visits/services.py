from dataclasses import dataclass
from django.db import transaction
from django.utils import timezone
from apps.org.models import Branch, Checkpoint, Agency
from .models import Visit, Purpose

@dataclass(slots=True)
class EntryData:
    is_vehicle: bool
    fio: str | None
    iin: str | None
    phone: str | None
    car_plate: str | None
    ttn: str | None
    purpose_id: str
    branch_id: str
    checkpoint_id: str
    agency_id: str | None = None

@transaction.atomic
def register_entry(data: EntryData) -> Visit:
    purpose = Purpose.objects.select_for_update().get(id=data.purpose_id)
    branch = Branch.objects.get(id=data.branch_id)
    checkpoint = Checkpoint.objects.get(id=data.checkpoint_id)
    agency = Agency.objects.get(id=data.agency_id) if data.agency_id else None

    visit = Visit.objects.create(
        branch=branch,
        checkpoint=checkpoint,
        agency=agency,
        is_vehicle=data.is_vehicle,
        fio=(data.fio or "").strip(),
        iin=(data.iin or "").strip(),
        phone=(data.phone or "").strip(),
        car_plate=(data.car_plate or "").strip(),
        ttn=(data.ttn or "").strip(),
        purpose=purpose,
    )
    return visit

@transaction.atomic
def register_exit(visit_id: str) -> Visit:
    visit = Visit.objects.select_for_update().get(id=visit_id)
    if not visit.exit_time:
        visit.exit_time = timezone.now()
        visit.save(update_fields=['exit_time'])
    return visit
