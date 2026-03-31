from django.contrib import admin
from .models import Question, InterviewResult

admin.site.register(Question)
admin.site.register(InterviewResult)