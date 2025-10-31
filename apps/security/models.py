from django.db import models
import uuid
from apps.org.models import Agency, Branch, Checkpoint

class Guard(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    agency = models.ForeignKey(Agency, on_delete=models.PROTECT, related_name='guards')
    full_name = models.CharField('ФИО', max_length=200)
    phone = models.CharField('Телефон', max_length=32, blank=True)
    photo = models.ImageField('Фото', upload_to='guards/', blank=True, null=True)
    is_active = models.BooleanField('Активен', default=True)

    class Meta:
        verbose_name = 'Охранник'
        verbose_name_plural = 'Охранники'
        indexes = [
            models.Index(fields=['agency', 'is_active']),
        ]
        ordering = ['full_name']

    def __str__(self) -> str:
        return self.full_name

class Shift(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    guard = models.ForeignKey(Guard, on_delete=models.PROTECT, related_name='shifts')
    branch = models.ForeignKey(Branch, on_delete=models.PROTECT)
    checkpoint = models.ForeignKey(Checkpoint, on_delete=models.PROTECT)
    start_at = models.DateTimeField('Начало смены')
    end_at = models.DateTimeField('Окончание смены', blank=True, null=True)

    class Meta:
        verbose_name = 'Смена'
        verbose_name_plural = 'Смены'
        indexes = [
            models.Index(fields=['branch', 'checkpoint', 'start_at']),
        ]
        ordering = ['-start_at']
