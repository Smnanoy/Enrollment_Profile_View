from django.shortcuts import get_object_or_404, render
from django.db.models import Q
from .models import Student

def student_list(request, pk=None):
    q = request.GET.get('q', '')
    students = Student.objects.all()
    if q:
        students = students.filter(
            Q(first_name__icontains=q) | Q(last_name__icontains=q) | Q(student_id__icontains=q)
        )
    selected = get_object_or_404(Student, pk=pk) if pk else None
    return render(request, 'students.html', {
        'students': students, 'selected': selected, 'q': q,
    })