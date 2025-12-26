from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100) 
    
    def __str__(self):
        return self.name  
    
class Doctor(models.Model):
    name = models.CharField(max_length=100, null=True)
    image = models.ImageField(upload_to='doctors/')
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return self.name
