from django.shortcuts import render
from .models import Car, Book, Person


def asosiy_sahifa(request):
    context = {}
    return render(request,'asosiy.html', context)


def car_list(request):
    cars = Car.objects.all()
    context = {
        'cars':cars
    }
    return render(request,'cars.html', context)

def book_list(request):
    books = Book.objects.all()
    context = {
        'books':books
    }
    return render(request,'book.html', context)


def person_list(request):
    persons = Person.objects.all()
    context = {
        'persons':persons
    }
    return render(request,'person.html', context)