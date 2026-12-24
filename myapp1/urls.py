from django.contrib import admin
from django.urls import path


from .import views
urlpatterns = [
    path ('',views.home),
    path('student/<int:id>/', views.stud_info),
]