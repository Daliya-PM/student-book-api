from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.permissions import AllowAny,IsAuthenticated,IsAuthenticatedOrReadOnly,IsAdminUser
# Create your views here.

class BookListCreate(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        qs=Book.objects.all().order_by("-id")
        ser=BookSerializer(qs,many=True)
        return Response(ser.data,status=status.HTTP_200_OK)
    def post(self,request):
        ser=BookSerializer(data=request.data)
        if ser.is_valid():
            obj=ser.save()
            return Response(BookSerializer(obj).data,status=status.HTTP_201_CREATED)
        return Response(ser.errors,status=status.HTTP_400_BAD_REQUEST)

class BookDetail(APIView):
    permission_classes = [IsAdminUser]
    def get_object(self,pk):
        return get_object_or_404(Book,pk=pk)
    def get(self,request,pk):
        obj=self.get_object(pk)
        ser=BookSerializer(obj)
        return Response(ser.data,status=status.HTTP_200_OK)

    def put(self,request,pk):
        obj=self.get_object(pk)
        ser=BookSerializer(instance=obj,data=request.data)
        if ser.is_valid():
            obj=ser.save()
            return Response(BookSerializer(obj).data,status=status.HTTP_200_OK)
        return Response(ser.errors,status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request,pk):
        obj=self.get_object(pk)
        ser=BookSerializer(instance=obj,data=request.data,partial=True)
        if ser.is_valid():
            obj=ser.save()
            return Response(BookSerializer(obj).data,status=status.HTTP_200_OK)
        return Response(ser.errors,status=status.HTTP_400_BAD_REQUEST)
    def delete(self,request,pk):
        obj=self.get_object(pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class BookListCreateGeneric(ListCreateAPIView):
    queryset = Book.objects.all().order_by("-id")
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]


class BookDetailGeneric(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAdminUser]





