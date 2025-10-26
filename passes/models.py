from django.db import models
from django.utils import timezone

class Employee(models.Model):
    full_name = models.CharField("ПІБ", max_length=200)
    position = models.CharField("Посада", max_length=120, blank=True)
    photo = models.ImageField("Фото", upload_to="employee_photos/", blank=True, null=True)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Співробітник"
        verbose_name_plural = "Співробітники"


class Pass(models.Model):
    TYPE_CHOICES = [("temporary", "Тимчасова"), ("permanent", "Постійна")]
    STATUS_CHOICES = [("active", "Активна"), ("blocked", "Блокована"), ("expired", "Прострочена")]

    number = models.CharField("Номер", max_length=50, unique=True)
    type = models.CharField("Тип", max_length=20, choices=TYPE_CHOICES)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default="active")
    issued_at = models.DateTimeField("Дата видачі", default=timezone.now)
    employee = models.ForeignKey(
        Employee, verbose_name="Співробітник", on_delete=models.SET_NULL, null=True, blank=True, related_name="passes"
    )

    def __str__(self):
        return self.number

    class Meta:
        verbose_name = "Перепустка"
        verbose_name_plural = "Перепустки"


class AccessLog(models.Model):
    ACTION_CHOICES = [("enter", "Вхід"), ("exit", "Вихід")]

    pass_obj = models.ForeignKey(Pass, verbose_name="Перепустка", on_delete=models.CASCADE, related_name="logs")
    timestamp = models.DateTimeField("Час", default=timezone.now)
    action = models.CharField("Дія", max_length=20, choices=ACTION_CHOICES)
    note = models.CharField("Примітка", max_length=255, blank=True)

    def __str__(self):
        return f"{self.pass_obj.number} {self.get_action_display()} {self.timestamp:%Y-%m-%d %H:%M}"

    class Meta:
        verbose_name = "Запис журналу"
        verbose_name_plural = "Записи журналу"
        ordering = ["-timestamp"]
