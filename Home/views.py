from django.shortcuts import render


def Home(request):
    return render(request, 'Home/index.html')


def About(request):
    return render(request, 'Others/about.html')


def Courses(request):
    return render(request, 'Courses/courses.html')


def Contact(request):
    return render(request, 'Others/contact.html')


def Team(request):
    return render(request, 'Team/team.html')


def Testimonial(request):
    return render(request, 'Others/testimonial.html')


def Login(request):
    return render(request, 'Auth/login.html')