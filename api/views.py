from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Q
from .models import HR, Question, Answer, Job
from .serializers import HRSerializer, QuestionSerializer, AnswerSerializer, JobSerializer


# ─── HR ───────────────────────────────────────────────────────────────────────
@api_view(['GET', 'POST'])
def hr_list(request):
    if request.method == 'GET':
        search = request.query_params.get('search', '')
        tool   = request.query_params.get('tool', '')
        hrs    = HR.objects.all()
        if search:
            hrs = hrs.filter(
                Q(company__icontains=search) |
                Q(hr_name__icontains=search) |
                Q(candidate_name__icontains=search) |
                Q(hr_email__icontains=search)
            )
        if tool:
            hrs = hrs.filter(tool__icontains=tool)
        return Response(HRSerializer(hrs, many=True).data)

    serializer = HRSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ─── QUESTIONS ────────────────────────────────────────────────────────────────
@api_view(['GET'])
def questions_by_topic(request, topic):
    valid = ['excel','sql','powerbi','python','aiml','tableau','rstats','stats','general']
    if topic not in valid:
        return Response({'error': 'Invalid topic'}, status=status.HTTP_400_BAD_REQUEST)
    search    = request.query_params.get('search', '')
    questions = Question.objects.filter(topic=topic)
    if search:
        questions = questions.filter(
            Q(question_text__icontains=search) |
            Q(answers__answer_text__icontains=search)
        ).distinct()
    return Response(QuestionSerializer(questions[:15], many=True).data)


@api_view(['GET'])
def recent_questions(request):
    """Unanswered questions — for experts to answer."""
    questions = Question.objects.filter(is_answered=False)
    return Response(QuestionSerializer(questions, many=True).data)


@api_view(['GET'])
def expert_answers(request):
    """All answered questions with their answers + search."""
    search    = request.query_params.get('search', '')
    questions = Question.objects.filter(is_answered=True)
    if search:
        questions = questions.filter(
            Q(question_text__icontains=search) |
            Q(answers__answer_text__icontains=search) |
            Q(answers__expert_name__icontains=search) |
            Q(topic__icontains=search)
        ).distinct()
    return Response(QuestionSerializer(questions, many=True).data)


@api_view(['GET'])
def all_questions(request):
    search    = request.query_params.get('search', '')
    questions = Question.objects.all()
    if search:
        questions = questions.filter(question_text__icontains=search)
    return Response(QuestionSerializer(questions, many=True).data)


@api_view(['POST'])
def add_question(request):
    serializer = QuestionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def add_answer(request):
    question_id = request.data.get('question_id')
    answer_text = request.data.get('answer_text')
    expert_name = request.data.get('expert_name', 'Expert')

    if not question_id or not answer_text:
        return Response({'error': 'question_id and answer_text are required'}, status=status.HTTP_400_BAD_REQUEST)
    try:
        question = Question.objects.get(id=question_id)
    except Question.DoesNotExist:
        return Response({'error': 'Question not found'}, status=status.HTTP_404_NOT_FOUND)

    answer = Answer.objects.create(question=question, answer_text=answer_text, expert_name=expert_name)
    return Response(AnswerSerializer(answer).data, status=status.HTTP_201_CREATED)


# ─── JOBS ─────────────────────────────────────────────────────────────────────
@api_view(['GET', 'POST'])
def job_list(request):
    if request.method == 'GET':
        search = request.query_params.get('search', '')
        jobs   = Job.objects.all()
        if search:
            jobs = jobs.filter(
                Q(title__icontains=search) |
                Q(company__icontains=search) |
                Q(location__icontains=search)
            )
        return Response(JobSerializer(jobs, many=True).data)

    serializer = JobSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ─── DASHBOARD STATS ──────────────────────────────────────────────────────────
@api_view(['GET'])
def dashboard_stats(request):
    return Response({
        'total_hr':               HR.objects.count(),
        'total_questions':        Question.objects.count(),
        'unanswered_questions':   Question.objects.filter(is_answered=False).count(),
        'answered_questions':     Question.objects.filter(is_answered=True).count(),
        'total_jobs':             Job.objects.count(),
        'recent_questions':       QuestionSerializer(Question.objects.order_by('-created_at')[:5], many=True).data,
        'recent_jobs':            JobSerializer(Job.objects.order_by('-created_at')[:3], many=True).data,
    })
