from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
# class Categories(models.Model):
#     category_name=models.CharField(max_length=50)
#     description=models.TextField()
#     picture=models.ImageField(upload_to='photos/%Y/%m/%d/', null=True,blank=True)
#     slug = models.SlugField(unique=True, null=True, blank=True)
#
#     def save(self,**kwargs):
#         if not self.slug:
#             original_slug=slugify(self.category_name)
#             slug=original_slug
#             cnt=0
#             while Categories.objects.filter(slug=slug).exists():
#                 slug=f"{original_slug}-{cnt}"
#                 cnt+=1
#             self.slug=slug
#         super().save(**kwargs)
#
#
#     def __str__(self):
#         return self.category_name
#
# class Products(models.Model):
#     product_name=models.CharField(max_length=50)
#     supplier=models.ManyToManyField("Suppliers")
#     category=models.ManyToManyField("Categories")
#     unit_price=models.IntegerField()
#     slug = models.SlugField(unique=True, null=True)
#
#     def save(self, **kwargs):
#         if not self.slug:
#             original_slug = slugify(self.product_name)
#             slug = original_slug
#             cnt = 0
#             while Products.objects.filter(slug=slug).exists():
#                 slug = f"{original_slug}-{cnt}"
#                 cnt += 1
#             self.slug = slug
#         super().save(**kwargs)
#
#
#     def __str__(self):
#         return self.product_name
#
# class Suppliers(models.Model):
#     company_name = models.CharField(max_length=100)
#     contact_title = models.CharField(max_length=100)
#     address = models.CharField(max_length=255, blank=True, null=True)
#     city = models.CharField(max_length=100, blank=True, null=True)
#     slug = models.SlugField(unique=True, null=True)
#
#     def save(self, **kwargs):
#         if not self.slug:
#             original_slug = slugify(self.company_name)
#             slug = original_slug
#             cnt = 0
#             while Suppliers.objects.filter(slug=slug).exists():
#                 slug = f"{original_slug}-{cnt}"
#                 cnt += 1
#             self.slug = slug
#         super().save(**kwargs)
#
#
#     def __str__(self):
#         return self.company_name
from django.db import models
from django.conf import settings

# class  Category(models.Model):
#     title=models.CharField(max_length=100)
#
#     def __str__(self):
#         return self.title
#
#
#
# class News(models.Model):
#     title=models.CharField(max_length=100, verbose_name="Sarlavha")
#     content=models.TextField(blank=True,null=True,verbose_name="Text")
#     created_ed=models.DateTimeField(auto_now_add=True,verbose_name="Add_data")
#     updated_ed=models.DateTimeField(auto_now=True)
#     photo=models.ImageField(upload_to='photos/%Y/%m/%d',blank=True,null=True)
#     is_bool=models.BooleanField(default=False, verbose_name='is_bool')
#     category=models.ForeignKey(Category,on_delete=models.CASCADE,default=1)
#     views=models.IntegerField()
#
#     def __str__(self):
#         return self.title


class Actor(models.Model):
    name = models.CharField(max_length=150)
    birthdate = models.DateField()

    def __str__(self):
        return self.name


class Movie(models.Model):
    name = models.CharField(max_length=150)
    year = models.IntegerField()
    genre = models.CharField(max_length=150)
    actor = models.ManyToManyField(Actor)

    def __str__(self):
        return self.name


class CommentMovie(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='movie_comments'
    )
    title = models.TextField()

    def __str__(self):
        return self.title