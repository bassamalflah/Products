from django.db import models

# Create your models here.


class Female(models.Model):
    name_female=models.CharField(max_length=50 ,null=True)
    def __str__(self):
        return self.name_female
class Male(models.Model):
    name_male=models.CharField(max_length=50 , null=True)
    girls=models.OneToOneField(Female,on_delete=models.CASCADE)
    def __str__(self):
        return self.name_male
    

# one zu viel
class Prod(models.Model):
    title=models.CharField(max_length=50 , null=True)
    def __str__(self):
        return self.title
    
class User(models.Model):
    name=models.CharField(max_length=50 ,null=True)
    prods=models.ForeignKey(Prod ,on_delete=models.CASCADE)
    def __str__(self):
        return self.name

# viel zu viel
# class Video(models.Model):
#     title=models.CharField(max_length=50 , null=True)
#     def __str__(self):
#         return self.title
    
# class UserName(models.Model):
#     name=models.CharField(max_length=50 ,null=True)
#     watch=models.ManyToManyField(Video,null=True)
#     def __str__(self):
#         return self.name

class Login(models.Model):
     username=models.CharField(max_length=50 )
     password=models.CharField(max_length=50 )