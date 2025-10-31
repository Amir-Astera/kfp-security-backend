from django.db import models
import uuid

class Branch(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField('Название филиала', max_length=200)
    is_active = models.BooleanField('Активен', default=True)

    class Meta:
        verbose_name = 'Филиал'
        verbose_name_plural = 'Филиалы'
        ordering = ['title']
        indexes = [
            models.Index(fields=['is_active', 'title']),
        ]

    def __str__(self) -> str:
        return self.title

class Checkpoint(models.Model):
    class Type(models.TextChoices):
        ENTRY = 'entry', 'Въезд'
        EXIT = 'exit', 'Выезд'
        BOTH = 'both', 'Универсальный'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    branch = models.ForeignKey(Branch, on_delete=models.PROTECT, related_name='checkpoints')
    title = models.CharField('Название КПП', max_length=200)
    type = models.CharField('Тип КПП', max_length=10, choices=Type.choices, default=Type.BOTH)
    is_active = models.BooleanField('Активен', default=True)

    class Meta:
        verbose_name = 'КПП'
        verbose_name_plural = 'КПП'
        ordering = ['branch__title', 'title']
        indexes = [
            models.Index(fields=['branch', 'type', 'is_active']),
        ]

    def __str__(self) -> str:
        return f'{self.branch}: {self.title}'

class Agency(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField('Агентство', max_length=200)
    inn = models.CharField('ИНН/БИН', max_length=20, blank=True)
    phone = models.CharField('Телефон', max_length=32, blank=True)
    email = models.EmailField('Email', blank=True)
    is_active = models.BooleanField('Активно', default=True)

    class Meta:
        verbose_name = 'Агентство'
        verbose_name_plural = 'Агентства'
        ordering = ['title']
        indexes = [
            models.Index(fields=['is_active', 'title']),
        ]

    def __str__(self) -> str:
        return self.title
