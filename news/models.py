from django.db import models

# Create your models here.
class Category(models.Model):
    type=models.CharField(max_length=30)

    def __str__(self):
        return self.type

class News(models.Model):
    title=models.CharField(max_length=150)
    desc=models.TextField()
    date=models.DateField()
    joined_at=models.DateTimeField(auto_now_add=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    location=models.CharField(max_length=100,blank=True,null=True)

    def __str__(self):
        return self.title


