from django.urls import path
from .views import asosiy_sahifa, car_list, book_list, person_list

urlpatterns = [
    path('home/', asosiy_sahifa, name='home'),
    path('home/cars/', car_list, name='cars'),
    path('home/books/', book_list, name='books'),
    path('home/persons/', person_list, name='persons')
]