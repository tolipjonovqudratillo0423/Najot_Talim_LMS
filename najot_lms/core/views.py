from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from django.utils import timezone
from .models import Course, Lesson, Task, Assignment, Progress
from .forms import RegisterForm, LoginForm, AssignmentForm


# Registration view
def register_view(request):
    """
    Handles new user registration.
    If request method is POST it creates a user, if GET it shows the form.
    """
    # If the user is already authenticated, redirect to dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        # Create the form with request data
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Save the user
            user = form.save()
            # Progress is created automatically via a signal (see signals.py).
            # Still, double-check and create it if it was not created.
            if not hasattr(user, 'progress'):
                Progress.objects.create(user=user)
            # Automatically log the user in after registration
            login(request, user)
            messages.success(request, f'Welcome, {user.username}! Your account has been created successfully.')
            return redirect('dashboard')
    else:
        # GET request - show an empty form
        form = RegisterForm()
    
    return render(request, 'register.html', {'form': form})


# Login view
def login_view(request):
    """
    Handles user login.
    Uses Django's built-in authentication.
    """
    # If the user is already authenticated, redirect to dashboard
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            # Get data from the form
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            # Authenticate the user
            user = authenticate(username=username, password=password)
            if user is not None:
                # Log the user in
                login(request, user)
                # Update streak
                if hasattr(user, 'progress'):
                    user.progress.update_streak()
                messages.success(request, f'Welcome back, {username}!')
                # Redirect to the page the user wanted to access, or to dashboard
                next_url = request.GET.get('next', 'dashboard')
                return redirect(next_url)
    else:
        form = LoginForm()
    
    return render(request, 'login.html', {'form': form})


# Logout view
@login_required  # Декоратор требует авторизации
def logout_view(request):
    """
    Logs the user out.
    """
    from django.contrib.auth import logout
    logout(request)
    messages.info(request, 'You have successfully logged out.')
    return redirect('login')


# Dashboard view
@login_required
def dashboard_view(request):
    """
    Shows the main page with courses and the user's progress.
    """
    # Get all courses
    courses = Course.objects.all().annotate(
        # Count lessons in each course
        lessons_count=Count('lessons')
    )
    
    # Get user progress
    progress = request.user.progress
    
    # Get recent assignments
    recent_assignments = Assignment.objects.filter(
        user=request.user
    ).select_related('task', 'task__lesson', 'task__lesson__course')[:5]
    
    # User statistics
    completed_lessons_count = progress.completed_lessons.count()
    total_assignments = Assignment.objects.filter(user=request.user).count()
    completed_assignments = Assignment.objects.filter(
        user=request.user, 
        status='completed'
    ).count()
    
    # Compute progress for each course
    completed_lessons_ids = set(progress.completed_lessons.values_list('id', flat=True))
    courses_with_progress = []
    for course in courses:
        course_lessons = course.lessons.all()
        total_lessons = course_lessons.count()
        completed_in_course = sum(1 for lesson in course_lessons if lesson.id in completed_lessons_ids)
        progress_percent = (completed_in_course / total_lessons * 100) if total_lessons > 0 else 0
        course.progress_percent = round(progress_percent)
        course.completed_lessons_count = completed_in_course
        course.total_lessons = total_lessons
        courses_with_progress.append(course)
    
    context = {
        'courses': courses_with_progress,
        'progress': progress,
        'recent_assignments': recent_assignments,
        'completed_lessons_count': completed_lessons_count,
        'total_assignments': total_assignments,
        'completed_assignments': completed_assignments,
    }
    
    return render(request, 'dashboard.html', context)


# Lesson view
@login_required
def lesson_view(request, lesson_id):
    """
    Shows lesson details and the list of tasks.
    """
    # Get the lesson or return 404 if it does not exist
    lesson = get_object_or_404(Lesson, id=lesson_id)
    
    # Get all tasks of the lesson
    tasks = lesson.tasks.all()
    
    # Get user's assignments for this lesson
    user_assignments_dict = {
        assignment.task.id: assignment 
        for assignment in Assignment.objects.filter(
            user=request.user,
            task__lesson=lesson
        )
    }
    
    # Attach assignment to each task for template convenience
    tasks_with_assignments = []
    for task in tasks:
        task.assignment = user_assignments_dict.get(task.id)
        tasks_with_assignments.append(task)
    
    # Check if the lesson is completed (all tasks completed)
    is_lesson_completed = all(
        task.id in user_assignments_dict and 
        user_assignments_dict[task.id].status == 'completed'
        for task in tasks
    ) if tasks else False
    
    # Count completed tasks
    completed_tasks_count = sum(
        1 for task in tasks 
        if task.id in user_assignments_dict and 
        user_assignments_dict[task.id].status == 'completed'
    )
    
    context = {
        'lesson': lesson,
        'tasks': tasks_with_assignments,
        'user_assignments': user_assignments_dict,
        'is_lesson_completed': is_lesson_completed,
        'completed_tasks_count': completed_tasks_count,
        'total_tasks_count': len(tasks),
    }
    
    return render(request, 'lesson.html', context)


# Assignment submission view
@login_required
def submit_assignment_view(request, task_id):
    """
    Handles user assignment submission.
    """
    # Get the task
    task = get_object_or_404(Task, id=task_id)
    
    # Check if an assignment already exists
    assignment, created = Assignment.objects.get_or_create(
        task=task,
        user=request.user,
        defaults={'content': ''}
    )
    
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            # Save solution
            assignment.content = form.cleaned_data['content']
            assignment.status = 'pending'
            assignment.save()
            
            messages.success(request, 'Your solution has been submitted for review!')
            return redirect('lesson', lesson_id=task.lesson.id)
    else:
        # If it was submitted before, show existing content
        initial_data = {'content': assignment.content} if assignment.content else {}
        form = AssignmentForm(initial=initial_data)
    
    context = {
        'task': task,
        'form': form,
        'assignment': assignment,
    }
    
    return render(request, 'assignment.html', context)


# Assignments page
@login_required
def assignments_view(request):
    """
    Shows all user assignments with their statuses.
    """
    # Get all user assignments
    assignments = Assignment.objects.filter(
        user=request.user
    ).select_related('task', 'task__lesson', 'task__lesson__course').order_by('-submitted_at')
    
    # Status stats
    stats = {
        'pending': assignments.filter(status='pending').count(),
        'submitted': assignments.filter(status='pending').count(),
        'reviewed': assignments.filter(status='rejected').count(),
        'approved': assignments.filter(status='completed').count(),
    }
    
    context = {
        'assignments': assignments,
        'stats': stats,
    }
    
    return render(request, 'assignments.html', context)


# Progress page
@login_required
def progress_view(request):
    """
    Shows detailed information about the user's progress.
    """
    progress = request.user.progress
    
    # Get all completed lessons
    completed_lessons = progress.completed_lessons.all().select_related('course')
    
    # Get all assignments with statuses
    assignments = Assignment.objects.filter(
        user=request.user
    ).select_related('task', 'task__lesson', 'task__lesson__course').order_by('-submitted_at')
    
    # Get all courses with computed progress
    all_courses = Course.objects.all()
    courses_with_progress = []
    completed_lessons_ids = set(completed_lessons.values_list('id', flat=True))
    
    for course in all_courses:
        course_lessons = course.lessons.all()
        total_lessons = course_lessons.count()
        completed_in_course = sum(1 for lesson in course_lessons if lesson.id in completed_lessons_ids)
        progress_percent = (completed_in_course / total_lessons * 100) if total_lessons > 0 else 0
        
        course.progress_percent = round(progress_percent)
        course.completed_lessons_count = completed_in_course
        course.total_lessons = total_lessons
        courses_with_progress.append(course)
    
    # Compute overall progress
    all_lessons_count = Lesson.objects.count()
    overall_progress = (completed_lessons.count() / all_lessons_count * 100) if all_lessons_count > 0 else 0
    
    # Stats
    stats = {
        'total_courses': Course.objects.count(),
        'completed_lessons': completed_lessons.count(),
        'total_assignments': assignments.count(),
        'completed_assignments': assignments.filter(status='completed').count(),
        'pending_assignments': assignments.filter(status='pending').count(),
        'rejected_assignments': assignments.filter(status='rejected').count(),
        'overall_progress': round(overall_progress),
    }
    
    context = {
        'progress': progress,
        'completed_lessons': completed_lessons,
        'assignments': assignments,
        'stats': stats,
        'courses_with_progress': courses_with_progress,
    }
    
    return render(request, 'progress.html', context)
