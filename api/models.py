from django.db import models


class HR(models.Model):
    candidate_name = models.CharField(max_length=200)
    company        = models.CharField(max_length=200)
    hr_name        = models.CharField(max_length=200)
    hr_email       = models.EmailField(blank=True, null=True)
    hr_linkedin    = models.CharField(max_length=300, blank=True)
    tool           = models.CharField(max_length=100, blank=True)   # Excel / SQL / Python etc.
    questions      = models.JSONField(default=list)
    created_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.company} — {self.hr_name}"


class Question(models.Model):
    TOPIC_CHOICES = [
        ('excel',   'Advanced Excel'),
        ('sql',     'SQL'),
        ('powerbi', 'Power BI'),
        ('python',  'Python'),
        ('aiml',    'AI & ML'),
        ('tableau', 'Tableau'),
        ('rstats',  'R Language'),
        ('stats',   'Statistics'),
        ('general', 'General'),
    ]
    topic         = models.CharField(max_length=20, choices=TOPIC_CHOICES)
    question_text = models.TextField()
    asked_by      = models.CharField(max_length=200, blank=True, default='Anonymous')
    is_answered   = models.BooleanField(default=False)
    created_at    = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.topic}] {self.question_text[:60]}"


class Answer(models.Model):
    question    = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    answer_text = models.TextField()
    expert_name = models.CharField(max_length=200, default='Expert')
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.question.is_answered = True
        self.question.save(update_fields=['is_answered'])

    def __str__(self):
        return f"{self.expert_name} → {self.question.question_text[:40]}"


class Job(models.Model):
    JOB_TYPE_CHOICES = [
        ('fulltime',    'Full-Time'),
        ('parttime',    'Part-Time'),
        ('internship',  'Internship'),
        ('freelance',   'Freelance'),
        ('contract',    'Contract'),
    ]
    title       = models.CharField(max_length=200)
    company     = models.CharField(max_length=200)
    location    = models.CharField(max_length=200, blank=True, default='Remote')
    description = models.TextField(blank=True)
    job_type    = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='fulltime')
    skills      = models.JSONField(default=list)
    posted_by   = models.CharField(max_length=200, blank=True)
    apply_link  = models.URLField(blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} @ {self.company}"
