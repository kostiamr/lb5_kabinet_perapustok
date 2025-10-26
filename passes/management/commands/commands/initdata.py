from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from passes.models import Employee, Pass, AccessLog
class Command(BaseCommand):
    help = "Створює адміна/юзера та демо-дані"
    def handle(self, *args, **kwargs):
        if not User.objects.filter(username="admin").exists():
            User.objects.create_user("admin", password="admin", is_staff=True, is_superuser=True)
            self.stdout.write(self.style.SUCCESS("Створено admin/admin"))
        else:
            self.stdout.write("Admin вже існує")
        if not User.objects.filter(username="user").exists():
            User.objects.create_user("user", password="user", is_staff=False)
            self.stdout.write(self.style.SUCCESS("Створено user/user"))
        else:
            self.stdout.write("User вже існує")
        if not Employee.objects.exists():
            e1 = Employee.objects.create(full_name="Іван Петров", position="Охорона")
            e2 = Employee.objects.create(full_name="Олена Коваль", position="HR")
            p1 = Pass.objects.create(number="111", type="temporary", status="active", employee=e1)
            p2 = Pass.objects.create(number="222", type="permanent", status="active", employee=e2)
            AccessLog.objects.create(pass_obj=p1, action="enter", note="Тестовий вхід")
            AccessLog.objects.create(pass_obj=p2, action="exit", note="Тестовий вихід")
            self.stdout.write(self.style.SUCCESS("Демо-дані додано"))
        else:
            self.stdout.write("Дані вже є")
