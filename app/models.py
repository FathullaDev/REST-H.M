from django.db import models

class Categories(models.Model):
    category_name=models.CharField(max_length=50)
    description=models.TextField()
    picture=models.ImageField(upload_to='photos/%Y/%m/%d/', null=True,blank=True)

    def __str__(self):
        return self.category_name

class Products(models.Model):
    product_name=models.CharField(max_length=50)
    supplier=models.ManyToManyField("Suppliers")
    category=models.ManyToManyField("Categories")
    unit_price=models.IntegerField()

    def __str__(self):
        return self.product_name

class Suppliers(models.Model):
    company_name = models.CharField(max_length=100)
    contact_title = models.CharField(max_length=100)
    address = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.company_name