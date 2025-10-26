
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from passes.models import Employee, Pass, AccessLog
from django.utils import timezone

class Command(BaseCommand):
    help = "Створює початкових користувачів і демо-дані"
    def handle(self, *args, **opts):
        admin, created = User.objects.get_or_create(username="admin", defaults={"is_staff": True, "is_superuser": True})
        if created: admin.set_password("admin"); admin.save(); self.stdout.write(self.style.SUCCESS("✔ admin/admin"))
        else: self.stdout.write("admin існує")
        user, created = User.objects.get_or_create(username="user", defaults={"is_staff": False, "is_superuser": False})
        if created: user.set_password("user"); user.save(); self.stdout.write(self.style.SUCCESS("✔ user/user"))
        else: self.stdout.write("user існує")
        if not Employee.objects.exists():
            e1 = Employee.objects.create(full_name="Іваненко Іван", position="Інженер")
            e2 = Employee.objects.create(full_name="Петренко Петро", position="Охоронець")
            p1 = Pass.objects.create(number="A-1001", type="permanent", status="active", employee=e1)
            p2 = Pass.objects.create(number="T-2002", type="temporary", status="active", employee=e2)
            AccessLog.objects.create(pass_obj=p1, action="enter", note="Ранковий прихід", timestamp=timezone.now())
            AccessLog.objects.create(pass_obj=p1, action="exit", note="Вихід", timestamp=timezone.now())
            AccessLog.objects.create(pass_obj=p2, action="enter", note="Відвідувач", timestamp=timezone.now())
            self.stdout.write(self.style.SUCCESS("✔ Демо-дані створено"))
        else:
            self.stdout.write("Дані вже існують")
