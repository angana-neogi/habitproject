from django.urls import path
from . import views

app_name = "habits"

urlpatterns = [
    path("", views.habit_list, name="habit_list"),
    path("add/", views.habit_create, name="habit_create"),
    path("<int:pk>/toggle/", views.habit_toggle_log, name="habit_toggle_log"),
    path("<int:pk>/delete/", views.habit_delete, name="habit_delete"),
]
