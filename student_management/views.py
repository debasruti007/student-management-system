from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Student, Achievement, Category, Department, Course, Batch
from django.contrib.auth.decorators import login_required


# --------------------- DASHBOARD ---------------------

def index(request):
    total = Student.objects.count()
    active = Student.objects.filter(status="Active").count()
    inactive = Student.objects.filter(status="Inactive").count()

    return render(request, 'student_management/index.html', {
        'total': total,
        'active': active,
        'inactive': inactive
    })


# --------------------- STUDENT CRUD ---------------------

# Add Student
@login_required
def add_student(request):
    batches = Batch.objects.all()

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        register_number = request.POST.get('register_number')
        batch_id = request.POST.get('batch')
        status = request.POST.get('status')

        batch = get_object_or_404(Batch, id=batch_id)

        Student.objects.create(
            name=name,
            email=email,
            register_number=register_number,
            batch=batch,
            status=status
        )

        return redirect('student_list')

    return render(request, 'student_management/add_student.html', {
        'batches': batches
    })


# View Student List with Search + Filter
@login_required
def student_list(request):
    students = Student.objects.all()

    search_query = request.GET.get('search')
    status_filter = request.GET.get('status')

    if search_query:
        students = students.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(register_number__icontains=search_query)
        )

    if status_filter:
        students = students.filter(status=status_filter)

    return render(request, 'student_management/student_list.html', {
        'students': students
    })


# View Student Details + Achievements
@login_required
def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    achievements = student.achievements.all()

    return render(request, 'student_management/student_detail.html', {
        'student': student,
        'achievements': achievements
    })


# Update Student
@login_required
def update_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    batches = Batch.objects.all()

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.register_number = request.POST.get("register_number")
        student.batch_id = request.POST.get("batch")
        student.status = request.POST.get("status")
        student.save()

        return redirect('student_list')

    return render(request, 'student_management/update_student.html', {
        'student': student,
        'batches': batches
    })




# Delete Student
@login_required
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('student_list')


# --------------------- ACHIEVEMENT CRUD ---------------------

# Add Achievement
@login_required
def add_achievement(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    categories = Category.objects.all()

    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
        date = request.POST.get('date')
        proof = request.FILES.get('proof')

        category = get_object_or_404(Category, id=category_id)

        Achievement.objects.create(
            student=student,
            title=title,
            description=description,
            category=category,
            date=date,
            proof=proof
        )

        return redirect('student_detail', student_id=student.id)

    return render(request, 'student_management/add_achievement.html', {
        'student': student,
        'categories': categories
    })


# Update Achievement
@login_required
def update_achievement(request, achievement_id):
    achievement = get_object_or_404(Achievement, id=achievement_id)
    categories = Category.objects.all()

    if request.method == "POST":
        achievement.title = request.POST.get('title')
        achievement.description = request.POST.get('description')
        category_id = request.POST.get('category')
        achievement.date = request.POST.get('date')
        achievement.status = request.POST.get('status')

        if request.FILES.get('proof'):
            achievement.proof = request.FILES.get('proof')

        achievement.category = get_object_or_404(Category, id=category_id)
        achievement.save()

        return redirect('student_detail', student_id=achievement.student.id)

    return render(request, 'student_management/update_achievement.html', {
        'achievement': achievement,
        'categories': categories
    })


# Delete Achievement
@login_required
def delete_achievement(request, achievement_id):
    achievement = get_object_or_404(Achievement, id=achievement_id)
    student_id = achievement.student.id
    achievement.delete()
    return redirect('student_detail', student_id=student_id) 