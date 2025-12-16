from django.db import models


class Car(models.Model):
    name = models.CharField(max_length=120)
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    color = models.CharField(max_length=15)
    type = models.CharField(max_length=50)
    price = models.IntegerField()
    is_new = models.BooleanField()


    def __str__(self):
      return self.name






class Book(models.Model):
    title = models.CharField(max_length=35)
    author = models.CharField(max_length=20)
    description = models.TextField()
    pages = models.IntegerField()
    is_new = models.BooleanField()
    price = models.IntegerField()

    def __str__(self):
        return self.title





from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    third_name = models.CharField(max_length=100, blank=True, null=True)
    birth_year = models.PositiveIntegerField()
    phone_number = models.CharField(max_length=20)
    address = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name} {self.surname}"
