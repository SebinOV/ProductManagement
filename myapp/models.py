from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=20)
    description=models.CharField(max_length=150)
    def __str__(self):
        return self.name
    
class product(models.Model):
    name=models.CharField(max_length=20)
    price=models.DecimalField(decimal_places=2,max_digits=10)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='product_image/',null=True ,blank=True)
    def __str__(self):
        return self.name