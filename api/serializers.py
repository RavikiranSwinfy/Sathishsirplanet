from rest_framework import serializers
from .models import HR, Question, Answer, Job


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Answer
        fields = ['id', 'answer_text', 'expert_name', 'created_at']


class QuestionSerializer(serializers.ModelSerializer):
    answers      = AnswerSerializer(many=True, read_only=True)
    answer_count = serializers.SerializerMethodField()

    class Meta:
        model  = Question
        fields = ['id', 'topic', 'question_text', 'asked_by', 'is_answered', 'created_at', 'answers', 'answer_count']

    def get_answer_count(self, obj):
        return obj.answers.count()


class HRSerializer(serializers.ModelSerializer):
    class Meta:
        model  = HR
        fields = ['id', 'candidate_name', 'company', 'hr_name', 'hr_email', 'hr_linkedin', 'tool', 'questions', 'created_at']


class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Job
        fields = ['id', 'title', 'company', 'location', 'description', 'job_type', 'skills', 'posted_by', 'apply_link', 'created_at']
