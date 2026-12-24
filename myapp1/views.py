from django.shortcuts import render, HttpResponse
from .serializers import student_serial
from rest_framework.renderers import JSONRenderer
from .models import student

# Create your views here.

def home(request):
    return HttpResponse("Rest_API")


def stud_info(request, id):
    obj_stu = student.objects.get(id=id)

    nati_stu = student_serial(obj_stu)

    json_data = JSONRenderer().render(nati_stu.data)

    return HttpResponse(json_data, content_type='application/json')