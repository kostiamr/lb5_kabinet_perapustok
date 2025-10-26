# passes/views.py
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import views as auth_views
from django.http import JsonResponse, HttpResponseForbidden, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.db.models import Q
from django.template.loader import select_template
from django.views.decorators.http import require_http_methods

from .models import Employee, Pass, AccessLog
from .forms import EmployeeForm, PassForm, LogForm


# ---------- helpers ----------

def render_html(request, templates, context):
    """
    Дозволяє вказати кілька кандидатів шаблонів.
    Повертає перший існуючий. Підтримує як рядок, так і список.
    """
    if isinstance(templates, (list, tuple)):
        template = select_template(list(templates))
    else:
        template = select_template([templates])
    return HttpResponse(template.render(context, request))


def is_admin(user):
    return user.is_authenticated and user.is_staff


# ---------- auth ----------

class LoginView(auth_views.LoginView):
    template_name = "login.html"


class LogoutView(auth_views.LogoutView):
    # LOGOUT виконуємо через POST; після виходу редірект на login
    next_page = "login"


def home_redirect(request):
    return redirect("passes")


# ---------- PASSES ----------

@login_required
def passes_list(request):
    q = (request.GET.get("q") or "").strip()
    qs = Pass.objects.select_related("employee").order_by("-id")
    if q:
        qs = qs.filter(
            Q(number__icontains=q) |
            Q(employee__full_name__icontains=q)
        )
    ctx = {"passes": qs, "q": q, "is_admin": is_admin(request.user)}
    return render_html(request, ["passes/list.html", "list.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["GET", "POST"])
def pass_create(request):
    form = PassForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Перепустку створено.")
            return redirect("passes")
        messages.error(request, f"Помилка збереження: {form.errors.as_text()}")
    ctx = {"form": form, "title": "Створити перепустку"}
    return render_html(request, ["passes/form.html", "form.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["GET", "POST"])
def pass_edit(request, pk):
    obj = get_object_or_404(Pass, pk=pk)
    form = PassForm(request.POST or None, instance=obj)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Зміни збережено.")
            return redirect("passes")
        messages.error(request, f"Помилка збереження: {form.errors.as_text()}")
    ctx = {"form": form, "title": f"Редагувати №{obj.number}"}
    return render_html(request, ["passes/form.html", "form.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["POST"])
def pass_delete(request, pk):
    get_object_or_404(Pass, pk=pk).delete()
    messages.warning(request, "Перепустку видалено.")
    return redirect("passes")


# ---------- EMPLOYEES (повний CRUD) ----------

@login_required
def employees_list(request):
    qs = Employee.objects.order_by("full_name")
    ctx = {"employees": qs, "is_admin": is_admin(request.user)}
    return render_html(request, ["passes/employees.html", "employees.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["GET", "POST"])
def employee_create(request):
    form = EmployeeForm(request.POST or None, request.FILES or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Співробітника створено.")
            return redirect("employees")
        messages.error(request, f"Помилка збереження: {form.errors.as_text()}")
    ctx = {"form": form, "title": "Створити співробітника"}
    return render_html(request, ["passes/form.html", "form.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["GET", "POST"])
def employee_edit(request, pk):
    obj = get_object_or_404(Employee, pk=pk)
    form = EmployeeForm(request.POST or None, request.FILES or None, instance=obj)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Дані співробітника збережено.")
            return redirect("employees")
        messages.error(request, f"Помилка збереження: {form.errors.as_text()}")
    ctx = {"form": form, "title": f"Редагувати: {obj.full_name}"}
    return render_html(request, ["passes/form.html", "form.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["POST"])
def employee_delete(request, pk):
    get_object_or_404(Employee, pk=pk).delete()
    messages.warning(request, "Співробітника видалено.")
    return redirect("employees")


# ---------- LOGS (повний CRUD) ----------

@login_required
def logs_list(request):
    logs = AccessLog.objects.select_related("pass_obj", "pass_obj__employee").order_by("-timestamp")
    ctx = {"logs": logs, "is_admin": is_admin(request.user)}
    return render_html(request, ["passes/logs.html", "logs.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["GET", "POST"])
def log_create(request):
    form = LogForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Подію додано.")
            return redirect("logs")
        messages.error(request, f"Помилка збереження: {form.errors.as_text()}")
    ctx = {"form": form, "title": "Додати подію до журналу"}
    return render_html(request, ["passes/form.html", "form.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["GET", "POST"])
def log_edit(request, pk):
    """
    Редагування запису журналу з гарантованим збереженням.
    Якщо форма невалідна — показуємо причини через messages
    і повертаємося на ту ж форму.
    """
    obj = get_object_or_404(AccessLog, pk=pk)
    if request.method == "POST":
        form = LogForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Запис журналу оновлено.")
            return redirect("logs")
        messages.error(request, f"Помилка збереження: {form.errors.as_text()}")
    else:
        form = LogForm(instance=obj)

    ctx = {"form": form, "title": f"Редагувати запис #{obj.id}"}
    return render_html(request, ["passes/form.html", "form.html"], ctx)


@login_required
@user_passes_test(is_admin)
@require_http_methods(["POST"])
def log_delete(request, pk):
    get_object_or_404(AccessLog, pk=pk).delete()
    messages.warning(request, "Запис журналу видалено.")
    return redirect("logs")


# ---------- JSON API (перегляд) ----------

@login_required
def api_passes(request):
    data = [{
        "id": p.id,
        "number": p.number,
        "type": p.get_type_display(),
        "status": p.get_status_display(),
        "employee": (p.employee.full_name if p.employee else None),
        "issued_at": p.issued_at.isoformat(),
        "employee_photo": (p.employee.photo.url if p.employee and p.employee.photo else None),
    } for p in Pass.objects.select_related("employee").order_by("-id")]
    return JsonResponse(data, safe=False)


@login_required
def api_passes_search(request):
    q = (request.GET.get("q") or "").strip()
    if not q:
        return JsonResponse([], safe=False)
    qs = Pass.objects.select_related("employee").filter(
        Q(number__icontains=q) | Q(employee__full_name__icontains=q)
    ).order_by("-id")[:50]
    data = [{
        "id": p.id,
        "number": p.number,
        "type": p.get_type_display(),
        "status": p.get_status_display(),
        "employee": (p.employee.full_name if p.employee else None),
        "employee_photo": (p.employee.photo.url if p.employee and p.employee.photo else None),
    } for p in qs]
    return JsonResponse(data, safe=False)
