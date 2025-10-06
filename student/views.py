from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes  # turn a function into an API view
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response # for JSON HTTP responses
from rest_framework import status # 3) HTTP status codes (201, 400, etc.)
from .models import Student # 4) our DB table
from .serializers import StudentSerializer   # 5) the serializer we just made

from rest_framework import viewsets,permissions

# Create your views here.

@api_view(['GET','POST']) #6) allow only GET (list) and POST (create)
@permission_classes([permissions.IsAuthenticated])
def student_list_create(request):
    if request.method=='GET':
        qs=Student.objects.all().order_by('id') # 8) QuerySet = many rows (latest first)
        ser=StudentSerializer(qs,many=True) # 9) many=True because qs is a collection
        return Response(ser.data,status=status.HTTP_200_OK) # 10) send JSON list
    ser=StudentSerializer(data=request.data) # 11) request.data is DRF’s parsed body:#If the client sent JSON, DRF already parsed it into a Python dict.
    if ser.is_valid():# 12) run validations (your validate_* too)
        obj=ser.save()
        return Response(StudentSerializer(obj).data,status=status.HTTP_201_CREATED)# 14) return the created object as JSON
    return Response(ser.errors,status=status.HTTP_400_BAD_REQUEST) # 15) show validation errors


@api_view(['GET','PUT','PATCH','DELETE'])
@permission_classes([permissions.IsAuthenticated])
def student_detail(request,pk):
    try:
        obj=Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({'detail':"Not Found"},status=status.HTTP_404_NOT_FOUND)
    if request.method=='GET':
        ser=StudentSerializer(obj)
        return Response(ser.data,status=status.HTTP_200_OK)
    if request.method=='PUT':
        #instance=obj, data=request.data → tells the serializer “update this row using this incoming data.”
        ser=StudentSerializer(instance=obj,data=request.data)
        if ser.is_valid():
            obj=ser.save() #calls update()
            return Response(StudentSerializer(obj).data,status=status.HTTP_200_OK)
        return Response(ser.errors,status=status.HTTP_400_BAD_REQUEST)
    if request.method=='PATCH':
        ser=StudentSerializer(instance=obj,data=request.data,partial=True)
        if ser.is_valid():
            obj=ser.save()
            return Response(StudentSerializer(obj).data,status=status.HTTP_200_OK)
        return Response(ser.errors,status=status.HTTP_400_BAD_REQUEST)
    if request.method=='DELETE':
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    #permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filterset_fields=['grade','age']

    def get_permissions(self):
        if self.action in['retrive','list']:
            return [permissions.AllowAny()]
        if self.action=='destroy':
            return [permissions.IsAdminUser()]
        return [permissions.IsAuthenticated()]




