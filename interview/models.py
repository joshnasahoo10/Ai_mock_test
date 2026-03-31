from django.db import models

class Question(models.Model):

    question = models.CharField(max_length=300)

    option1 = models.CharField(max_length=200, blank=True, default="")
    option2 = models.CharField(max_length=200, blank=True, default="")
    option3 = models.CharField(max_length=200, blank=True, default="")
    option4 = models.CharField(max_length=200, blank=True, default="")

    # Allow existing questions to migrate without needing a default value.
    # Store the correct option text (must match one of option1..option4).
    correct_option = models.CharField(max_length=200, blank=True, default="")

    def __str__(self):
        return self.question


class InterviewResult(models.Model):
    username = models.CharField(max_length=100)
    score = models.IntegerField()
    total = models.IntegerField()