from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import User, Course, StudyMaterial, Schedule, Subject
from datetime import datetime, timedelta
import random
import string

def generate_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=8))

def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.get_full_name()}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Неверный логин или пароль')
    
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    messages.info(request, 'Вы вышли из системы')
    return redirect('login')

@login_required
def dashboard(request):
    user = request.user
    
    if user.role == 'admin':
        return admin_dashboard(request)
    elif user.role == 'teacher':
        return teacher_dashboard(request)
    elif user.role == 'student':
        return student_dashboard(request)
    
    return redirect('login')

def admin_dashboard(request):
    if request.user.role != 'admin':
        return HttpResponseForbidden("Доступ запрещен")
    
    teachers = User.objects.filter(role='teacher')
    students = User.objects.filter(role='student')
    courses = Course.objects.all()
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create_user':
            username = request.POST.get('username')
            password = generate_password()
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            role = request.POST.get('role')
            email = request.POST.get('email')
            
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Пользователь с таким логином уже существует')
            else:
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    first_name=first_name,
                    last_name=last_name,
                    role=role,
                    email=email
                )
                messages.success(request, f'Пользователь создан! Логин: {username}, Пароль: {password}')
        
        elif action == 'create_subject':
            name = request.POST.get('name')
            Subject.objects.create(name=name)
            messages.success(request, f'Предмет "{name}" создан')
        
        elif action == 'create_course':
            name = request.POST.get('name')
            subject_id = request.POST.get('subject')
            teacher_id = request.POST.get('teacher')
            
            subject = Subject.objects.get(id=subject_id)
            teacher = User.objects.get(id=teacher_id)
            Course.objects.create(name=name, subject=subject, teacher=teacher)
            messages.success(request, f'Курс "{name}" создан')
        
        elif action == 'assign_student':
            course_id = request.POST.get('course')
            student_id = request.POST.get('student')
            
            course = Course.objects.get(id=course_id)
            student = User.objects.get(id=student_id)
            course.students.add(student)
            messages.success(request, f'Студент добавлен в курс')
        
        elif action == 'add_schedule':
            course_id = request.POST.get('course')
            date = request.POST.get('date')
            start_time = request.POST.get('start_time')
            end_time = request.POST.get('end_time')
            
            course = Course.objects.get(id=course_id)
            Schedule.objects.create(
                course=course,
                date=date,
                start_time=start_time,
                end_time=end_time
            )
            messages.success(request, 'Занятие добавлено в расписание')
        
        elif action == 'upload_material':
            course_id = request.POST.get('course')
            title = request.POST.get('title')
            file = request.FILES.get('file')
            
            course = Course.objects.get(id=course_id)
            StudyMaterial.objects.create(course=course, title=title, file=file)
            messages.success(request, 'Материал загружен')
    
    context = {
        'teachers': teachers,
        'students': students,
        'courses': courses,
        'subjects': Subject.objects.all(),
    }
    return render(request, 'admin_dashboard.html', context)

def teacher_dashboard(request):
    if request.user.role != 'teacher':
        return HttpResponseForbidden("Доступ запрещен")
    
    # Получаем текущую неделю
    today = datetime.now().date()
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)
    
    # Курсы учителя
    courses = Course.objects.filter(teacher=request.user)
    
    # Расписание на неделю
    schedule = Schedule.objects.filter(
        course__in=courses,
        date__range=[start_of_week, end_of_week]
    ).order_by('date', 'start_time')
    
    # Студенты
    students = User.objects.filter(student_courses__in=courses).distinct()
    
    context = {
        'courses': courses,
        'schedule': schedule,
        'students': students,
        'week_start': start_of_week,
        'week_end': end_of_week,
    }
    return render(request, 'teacher_dashboard.html', context)

def student_dashboard(request):
    if request.user.role != 'student':
        return HttpResponseForbidden("Доступ запрещен")
    
    # Получаем текущую неделю
    today = datetime.now().date()
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)
    
    # Курсы студента
    courses = request.user.student_courses.all()
    
    # Расписание на неделю
    schedule = Schedule.objects.filter(
        course__in=courses,
        date__range=[start_of_week, end_of_week]
    ).order_by('date', 'start_time')
    
    context = {
        'courses': courses,
        'schedule': schedule,
        'week_start': start_of_week,
        'week_end': end_of_week,
    }
    return render(request, 'student_dashboard.html', context)

@login_required
def download_material(request, material_id):
    material = get_object_or_404(StudyMaterial, id=material_id)
    
    # Проверяем доступ
    if request.user.role == 'student':
        if not material.course.students.filter(id=request.user.id).exists():
            return HttpResponseForbidden("Доступ запрещен")
    elif request.user.role == 'teacher':
        if material.course.teacher != request.user:
            return HttpResponseForbidden("Доступ запрещен")
    
    response = HttpResponse(material.file, content_type='application/octet-stream')
    response['Content-Disposition'] = f'attachment; filename="{material.file.name}"'
    return response