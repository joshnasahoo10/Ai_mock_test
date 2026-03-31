from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Question, InterviewResult
import random
import json

def register_user(request):

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, password=password)

        return redirect('login')

    return render(request, 'register.html')

# How long the interview is allowed to run (in seconds).
INTERVIEW_DURATION_SECONDS = 5 * 60


def home(request):
    return render(request, 'home.html')


def start_interview(request):

    questions = list(Question.objects.all())
    random.shuffle(questions)

    selected_questions = questions[:5]

    request.session['questions'] = [q.id for q in selected_questions]
    request.session['interview_start_ts'] = timezone.now().timestamp()
    request.session['interview_duration'] = INTERVIEW_DURATION_SECONDS

    return render(
        request,
        'interview.html',
        {
            'questions': selected_questions,
            'duration_seconds': INTERVIEW_DURATION_SECONDS,
        },
    )


def submit_interview(request):

    question_ids = request.session.get('questions')
    questions = Question.objects.filter(id__in=question_ids)

    # If time has expired, treat this as a timed-out submission.
    start_ts = request.session.get('interview_start_ts')
    duration = request.session.get('interview_duration', INTERVIEW_DURATION_SECONDS)
    expired = False

    if start_ts is None or (timezone.now().timestamp() - start_ts) > duration:
        expired = True

    score = 0
    total = len(questions)

    if not expired:
        for q in questions:
            selected = request.POST.get(str(q.id))
            if selected == q.correct_option:
                score += 1

    InterviewResult.objects.create(
        username=request.user.username,
        score=score,
        total=total,
    )

    percentage = int((score / total) * 100) if total > 0 else 0

    return render(request, 'result.html', {
        'score': score,
        'total': total,
        'percentage': percentage,
        'expired': expired,
    })

def login_user(request):

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        # Allow only students
        if user is not None and not user.is_staff:
            login(request, user)
            return redirect('start')

        else:
            return render(request, 'login.html', {
                'error': 'Student login only. Teachers must use Teacher Login.'
            })

    return render(request, 'login.html')
def teacher_dashboard(request):

    results = InterviewResult.objects.all()

    return render(request, 'dashboard.html', {
        'results': results
    })


def leaderboard(request):

    results = InterviewResult.objects.order_by('-score')[:10]

    return render(request,'leaderboard.html',{
        'results': results
    })


def performance_graph(request):
    results = InterviewResult.objects.all()
    usernames = [r.username for r in results]
    scores = [r.score for r in results]
    return render(request, 'graph.html', {
        'usernames_json': json.dumps(usernames),
        'scores_json': json.dumps(scores),
    })

def teacher_login(request):

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')

        else:
            return render(request, 'teacher_login.html', {'error': 'Invalid Teacher Login'})

    return render(request, 'teacher_login.html')


def register_teacher(request):

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'register1.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, password=password)
        user.is_staff = True
        user.save()

        return redirect('teacher_login')

    return render(request, 'register1.html')
    

def logout_user(request):
    logout(request)
    return redirect('home')