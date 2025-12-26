from django.shortcuts import render, get_object_or_404
from .models import Doctor, Department

# Show all doctors
def home(request):
    doctors = Doctor.objects.all()
    return render(request, 'home.html', {'doc': doctors})

# Dynamic department view
def department_doctors(request, dept_id):
    # Get the department object or 404 if not found
    department = get_object_or_404(Department, id=dept_id)
    
    # Filter doctors by this department
    doctors = Doctor.objects.filter(department=department)
    
    # Pass doctors and department to template
    return render(request, 'home.html', {'doc': doctors, 'department': department})
