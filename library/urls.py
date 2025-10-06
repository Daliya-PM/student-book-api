from django.urls import path
from . import views



urlpatterns=[path('books-apiview/',views.BookListCreate.as_view(),name='books-api-view-list-create'),
             path('books-apiview/<int:pk>/',views.BookDetail.as_view(),name='books-api-view-detail'),
             path('books-generic/',views.BookListCreateGeneric.as_view(),name='books-generic'),
             path('books-generic/<int:pk>/',views.BookDetailGeneric.as_view(),name='books-detail-generic')]