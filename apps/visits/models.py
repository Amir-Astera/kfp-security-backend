from django.db import models
import uuid
from apps.org.models import Branch, Checkpoint, Agency

class Purpose(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField('Цель визита', max_length=120, unique=True)
    is_active = models.BooleanField('Активна', default=True)

    class Meta:
        verbose_name = 'Цель визита'
        verbose_name_plural = 'Цели визитов'
        ordering = ['title']

    def __str__(self) -> str:
        return self.title

class Visit(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    branch = models.ForeignKey(Branch, on_delete=models.PROTECT)
    checkpoint = models.ForeignKey(Checkpoint, on_delete=models.PROTECT)
    agency = models.ForeignKey(Agency, on_delete=models.PROTECT, blank=True, null=True)

    is_vehicle = models.BooleanField('Транспорт', default=False)
    fio = models.CharField('ФИО', max_length=200, blank=True)
    iin = models.CharField('ИИН', max_length=12, blank=True)
    phone = models.CharField('Телефон', max_length=32, blank=True)
    car_plate = models.CharField('Госномер', max_length=20, blank=True)
    ttn = models.CharField('Накладная', max_length=40, blank=True)

    purpose = models.ForeignKey(Purpose, on_delete=models.PROTECT)
    entry_time = models.DateTimeField('Время въезда', auto_now_add=True)
    exit_time = models.DateTimeField('Время выезда', blank=True, null=True)

    class Meta:
        verbose_name = 'Визит'
        verbose_name_plural = 'Визиты'
        indexes = [
            models.Index(fields=['exit_time']),
            models.Index(fields=['iin']),
            models.Index(fields=['car_plate']),
            models.Index(fields=['ttn']),
            models.Index(fields=['branch', 'checkpoint', 'entry_time']),
        ]
        ordering = ['-entry_time']

    def __str__(self) -> str:
        return f'{self.fio or self.car_plate or self.iin} ({self.entry_time:%Y-%m-%d %H:%M})'
