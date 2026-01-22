from django.db import models

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()

class Customer(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    password = models.CharField(max_length=40)
    number = models.BigIntegerField()
    profile = models.FileField()
    city = models.CharField(max_length=100)
    address = models.TextField()
    pincode = models.BigIntegerField()
    status = models.CharField(max_length=20,default='onhold')

class Vendor(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    password = models.CharField(max_length=40)
    number = models.BigIntegerField()
    profile = models.FileField()
    city = models.CharField(max_length=100)
    address = models.TextField()
    pincode = models.BigIntegerField()
    status = models.CharField(max_length=20, default='onhold')

class Admin(models.Model):
    email = models.EmailField()
    password = models.CharField(max_length=40)

class Notifications(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date_time = models.DateTimeField(auto_now_add=True)

class Blog(models.Model):
    email = models.EmailField()
    title = models.CharField(max_length=50)
    description = models.TextField()
    image = models.FileField()
    date_time = models.DateTimeField(auto_now_add=True)

class Lock(models.Model):
    email = models.EmailField()
    title = models.CharField(max_length=50)
    address = models.TextField()
    number = models.BigIntegerField()
    description = models.TextField()
    image = models.FileField()
    cost_per_hour = models.IntegerField()
    capacity = models.BigIntegerField()
    locker_type = models.CharField(max_length=100)
    city = models.CharField(max_length=50)

class BookLocker(models.Model):
    email = models.EmailField()
    locker_id = models.ForeignKey(Lock,on_delete=models.CASCADE)
    name = models.TextField(max_length=100)
    aadhar_no = models.BigIntegerField()
    aadhar_pic = models.FileField()
    number = models.BigIntegerField()
    capacity = models.CharField(max_length=100)
    image = models.FileField()
    description = models.TextField()
    start_datetime = models.DateTimeField()
    no_of_hours = models.BigIntegerField()
    expected_datetime = models.DateTimeField()
    total_cost = models.BigIntegerField()
    checkout_datetime = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default='Draft')
    final_amount = models.CharField(max_length=100)
