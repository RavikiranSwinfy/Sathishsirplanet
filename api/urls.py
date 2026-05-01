from django.urls import path
from . import views

urlpatterns = [
    # HR
    path('hr/',                      views.hr_list,            name='hr-list'),

    # Questions
    path('questions/<str:topic>/',   views.questions_by_topic, name='questions-by-topic'),
    path('questions/',               views.all_questions,       name='all-questions'),
    path('recent-questions/',        views.recent_questions,    name='recent-questions'),
    path('expert-answers/',          views.expert_answers,      name='expert-answers'),
    path('add-question/',            views.add_question,        name='add-question'),
    path('add-answer/',              views.add_answer,          name='add-answer'),

    # Jobs
    path('jobs/',                    views.job_list,            name='job-list'),

    # Dashboard
    path('dashboard/',               views.dashboard_stats,     name='dashboard-stats'),
]
