from django.contrib.auth.models import User
from django.db import models


class Watchlist(models.Model):
    STATUS_CHOICES = [
        ("planned", "Planned"),
        ("submitted", "Submitted"),
        ("accepted", "Accepted"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    conference_id = models.IntegerField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="planned",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "conference_id")

    def __str__(self):
        return f"{self.user_id} — conference {self.conference_id}"
