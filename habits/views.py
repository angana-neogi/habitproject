from django.shortcuts import render, redirect, get_object_or_404
from datetime import date, datetime
from .models import Habit, HabitLog
from .forms import HabitForm

# Show list of habits with plant stage, streak info, and reminders
def habit_list(request):
    habits = Habit.objects.all()
    today = date.today()
    now = datetime.now().time()

    # Fast lookup of habits done today
    done_today_ids = set(
        HabitLog.objects.filter(date=today).values_list('habit_id', flat=True)
    )

    habit_data = []
    upcoming_reminders = []

    for habit in habits:
        streak = habit.get_streak()

        # 🌱 Choose plant stage based on streak
        if streak >= 30:
            plant = "🌳"  # Big tree
        elif streak >= 7:
            plant = "🪴"  # Potted plant
        else:
            plant = "🌱"  # Seedling

        habit_info = {
            "habit": habit,
            "streak": streak,
            "plant": plant,
            "done_today": habit.id in done_today_ids,
        }
        habit_data.append(habit_info)

        # ✅ Collect upcoming reminders for today
        if habit.reminder_time and habit.reminder_time > now:
            upcoming_reminders.append(habit)

    return render(request, "habits/habit_list.html", {
        "habit_data": habit_data,
        "today": today,
        "upcoming_reminders": upcoming_reminders,
    })


# Create a new habit
def habit_create(request):
    if request.method == "POST":
        form = HabitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("habits:habit_list")
    else:
        form = HabitForm()
    return render(request, "habits/habit_form.html", {"form": form})


# Toggle log for today's date
def habit_toggle_log(request, pk):
    habit = get_object_or_404(Habit, pk=pk)
    if request.method == "POST":
        today = date.today()
        log, created = HabitLog.objects.get_or_create(habit=habit, date=today)
        if not created:
            log.delete()
    return redirect("habits:habit_list")


# Delete a habit
def habit_delete(request, pk):
    habit = get_object_or_404(Habit, pk=pk)
    if request.method == "POST":
        habit.delete()
        return redirect("habits:habit_list")
    return render(request, "habits/habit_confirm_delete.html", {"habit": habit})
