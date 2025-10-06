from django.urls import path,include
from rest_framework.routers import DefaultRouter

from . import views

#router=DefaultRouter()
#router.register("student-vs",views.StudentViewSet,basename='student')

urlpatterns=[path('students/',views.student_list_create,name='students_list_create'),
             path('students/<int:pk>/',views.student_detail,name='student_detail'),]
             #path("",include(router.urls))]