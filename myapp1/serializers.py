from rest_framework import serializers
from .models import student

class student_serial(serializers.ModelSerializer):

    class Meta:
        model = student
        fields = '__all__'


