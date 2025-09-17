from django.contrib import admin
from .models import Habit, HabitLog

# Register your models here.

@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'current_streak')
    search_fields = ('name',)

@admin.register(HabitLog)
class HabitLogAdmin(admin.ModelAdmin):
    list_display = ('habit', 'date')
    list_filter = ('date', 'habit')