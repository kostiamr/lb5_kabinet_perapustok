from django.urls import path
from . import views

urlpatterns = [
    # auth
    path("login/", views.LoginView.as_view(), name="login"),
    path("logout/", views.LogoutView.as_view(), name="logout"),

    # home -> passes
    path("", views.home_redirect, name="home"),

    # passes
    path("passes/", views.passes_list, name="passes"),
    path("passes/create/", views.pass_create, name="pass_create"),
    path("passes/<int:pk>/edit/", views.pass_edit, name="pass_edit"),
    path("passes/<int:pk>/delete/", views.pass_delete, name="pass_delete"),

    # employees (full CRUD)
    path("employees/", views.employees_list, name="employees"),
    path("employees/create/", views.employee_create, name="employee_create"),
    path("employees/<int:pk>/edit/", views.employee_edit, name="employee_edit"),
    path("employees/<int:pk>/delete/", views.employee_delete, name="employee_delete"),

    # logs (full CRUD)
    path("logs/", views.logs_list, name="logs"),
    path("logs/create/", views.log_create, name="log_create"),
    path("logs/<int:pk>/edit/", views.log_edit, name="log_edit"),
    path("logs/<int:pk>/delete/", views.log_delete, name="log_delete"),

    # api (read-only)
    path("api/passes/", views.api_passes, name="api_passes"),
    path("api/passes/search/", views.api_passes_search, name="api_passes_search"),
]
