from django.contrib import admin

# Register your models here.
from .models import Car, Book, Person
admin.site.register(Car)
admin.site.register(Book)
admin.site.register(Person)