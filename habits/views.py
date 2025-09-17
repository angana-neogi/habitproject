from django.shortcuts import render,  redirect, get_object_or_404
from datetime import date
from .models import Habit, HabitLog
from .forms import HabitForm

# Create your views here.
def habit_list(request):
    habits = Habit.objects.all()
    today = date.today()
    # IDs of habits done today (fast lookup in template)
    done_today_ids = set(HabitLog.objects.filter(date=today).values_list('habit_id', flat=True))
    habit_data = []
    for habit in habits:
        # Get streak count (assuming you have Habit.get_streak() in your models)
        streak = habit.get_streak()

        # Decide plant stage based on streak
        if streak >= 30:
            plant = "🌳"  # Big tree
        elif streak >= 7:
            plant = "🪴"  # Little bush
        else:
            plant = "🌱"  # Seedling

        habit_data.append({
            "habit": habit,
            "streak": streak,
            "plant": plant,
            "done_today": habit.id in done_today_ids
        })
    return render(request, "habits/habit_list.html", {
        "habits": habits,
        "today": today,
        "done_today_ids": done_today_ids,
    })

def habit_create(request):
    if request.method == "POST":
        form = HabitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("habits:habit_list")
    else:
        form = HabitForm()
    return render(request, "habits/habit_form.html", {"form": form})

def habit_toggle_log(request, pk):
    """Toggle today's log for a habit (POST only)"""
    habit = get_object_or_404(Habit, pk=pk)
    if request.method == "POST":
        today = date.today()
        log, created = HabitLog.objects.get_or_create(habit=habit, date=today)
        if not created:
            log.delete()
    return redirect("habits:habit_list")

def habit_delete(request, pk):
    habit = get_object_or_404(Habit, pk=pk)
    if request.method == "POST":
        habit.delete()
        return redirect("habits:habit_list")
    return render(request, "habits/habit_confirm_delete.html", {"habit": habit})

 
