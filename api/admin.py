from django.contrib import admin
from .models import HR, Question, Answer, Job

@admin.register(HR)
class HRAdmin(admin.ModelAdmin):
    list_display  = ['company', 'hr_name', 'candidate_name', 'tool', 'created_at']
    search_fields = ['company', 'hr_name', 'candidate_name', 'tool']
    list_filter   = ['tool']

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display  = ['topic', 'question_text', 'asked_by', 'is_answered', 'created_at']
    list_filter   = ['topic', 'is_answered']
    search_fields = ['question_text', 'asked_by']

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display  = ['expert_name', 'question', 'created_at']
    search_fields = ['expert_name', 'answer_text']

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display  = ['title', 'company', 'location', 'job_type', 'created_at']
    list_filter   = ['job_type']
    search_fields = ['title', 'company', 'location']
