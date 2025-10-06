from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields=['id','name','age','grade']
        read_only_fields=['id']

    def validate_age(self,value):
        if value<4 or value>25:
            raise serializers.ValidationError("Age must be between 4 and 25")
        return value

    def validate_grade(self,value):
        if value<1 or value>12:
            raise serializers.ValidationError("Grade must be between 1 and 12")
        return value