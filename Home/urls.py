from django.urls import path
from . import views


urlpatterns = [
    path('', views.Home, name='home'),
    path('about/', views.About, name='about'),
    path('courses/', views.Courses, name='courses'),
    path('contact/', views.Contact, name='contact'),
    path('team/', views.Team, name='team'),
    path('testimonial/', views.Testimonial, name='testimonial'),
    path('login/', views.Login, name='login'),
]