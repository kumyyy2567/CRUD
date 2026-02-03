from django.db import models

class Employee(models.Model):
    empno  = models.IntegerField(primary_key=True)  # Primary key
    ename  = models.CharField(max_length=50)
    salary = models.FloatField()
    job    = models.CharField(max_length=50)




