from django.shortcuts import render

def courses(request):
    return render(request, 'Courses/courses.html')

def course_detail(request):
    return render(request, 'Others/single.html')