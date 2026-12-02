from django.shortcuts import render


def team(request):
    return render(request, 'Team/team.html')

def instructor(request):
    return render(request, 'others/instructor.html')