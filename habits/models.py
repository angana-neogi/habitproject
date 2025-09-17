from django.db import models
from django.utils import timezone
from datetime import date, timedelta

class Habit(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    reminder_time = models.TimeField(null=True, blank=True)
    
    @property
    def current_streak(self):
        """Expose get_streak as a property for admin & templates."""
        return self.get_streak()

    def get_streak(self):
        """
        Returns consecutive days (including today) the habit was done.
        """
        logs = self.logs.order_by('-date')  # newest first
        streak = 0
        today = date.today()

        for i, log in enumerate(logs):
            expected_date = today - timedelta(days=i)
            if log.date == expected_date:
                streak += 1
            else:
                break
        return streak

    def get_weekly_status(self, days=7):
        """
        Returns a list of tuples (date, done_bool) for the last `days` days.
        Example: [(2025-09-16, True), (2025-09-15, False), ...]
        """
        today = date.today()
        dates = [today - timedelta(days=i) for i in range(days)]
        done_dates = set(self.logs.values_list('date', flat=True))
        return [(d, d in done_dates) for d in dates]

    def __str__(self):
        return self.name


class HabitLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name="logs")
    date = models.DateField(default=timezone.now)

    class Meta:
        unique_together = ('habit', 'date')  # no duplicate logs per day
        ordering = ['-date']

    def __str__(self):
        return f"{self.habit.name} - {self.date}"
