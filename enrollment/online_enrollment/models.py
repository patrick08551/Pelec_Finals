from django.db import models

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    Middle_Initial = models.CharField(max_length=100)
    Birthdate = models.CharField(max_length=100)
    Contact_No = models.CharField(max_length=100)

    def _str_(self):
        return f'{self.first_name}'
    
class Enrollment(models.Model):
    Program = models.CharField(max_length = 100)
    Student_ID = models.CharField(max_length = 100)
    Subject = models.CharField(max_length = 100)
    Semester = models.CharField(max_length = 100)
    Academic_year = models.CharField(max_length = 100)

    def _str_(self):
        return f'{self.Program}'

class Address(models.Model):
    Province = models.CharField(max_length = 100)
    Municipality = models.CharField(max_length = 100)
    Postal_Id = models.CharField(max_length = 100)
    Brgy = models.CharField(max_length = 100)
    Permanent_address = models.CharField(max_length = 100)

    def _str_(self):
        return f'{self.Province}'
    
class Payment(models.Model):
    Email = models.CharField(max_length = 100)
    Password = models.CharField(max_length = 100)
    Name = models.CharField(max_length = 100)
    Payment = models.CharField(max_length = 100)
    Balance_remaining = models.CharField(max_length = 100)

    def _str_(self):
        return f'{self.Email}'
    
# ACCOUNTS