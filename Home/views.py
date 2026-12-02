from django.shortcuts import render


def home(request):
    return render(request, 'Home/home.html')


def about(request):
    return render(request, 'Others/about.html')



def contact(request):
    return render(request, 'Others/contact.html')



def testimonial(request):
    return render(request, 'Others/testimonial.html')


