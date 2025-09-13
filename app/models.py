from django.db import models

class DetectionResult(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    occupied = models.IntegerField()
    available = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.timestamp} | Occ: {self.occupied}, Avail: {self.available}"


class Registration(models.Model):
    username = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=20)  # store hashed passwords

    def __str__(self):
        return self.username
