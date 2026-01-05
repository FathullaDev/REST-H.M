import re

from rest_framework import serializers

from app.models import *
"""
news jadvalidagi titleda raqam yoqligini tekshirish
newsdan keyin ism familiyani qoshib saqlash
category titleda bosh harf kichikina bolsa raqam bolsa xato qaytarsin (group n71 deb qaytarsin)
"""
# class CategorySerializer(serializers.ModelSerializer):
#     class Meta:
#         model =Categories
#         fields="__all__"
#
# class ProductsSerializer(serializers.ModelSerializer):
#     class Meta:
#         model=Products
#         fields="__all__"
#
# class SuppliersSerializer(serializers.ModelSerializer):
#     class Meta:
#         model=Suppliers
#         fields="__all__"

# class CategorySerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     category_name = serializers.CharField(max_length=50)
#     description = serializers.CharField(max_length=50)
#     slug = serializers.SlugField(read_only=True)
#
#     def create(self, validated_data):
#         return Categories.objects.create(**validated_data)
#
#     def update(self, instance, validated_data):
#         instance.category_name = validated_data.get('category_name', instance.category_name)
#         instance.description = validated_data.get('description', instance.description)
#         instance.save()
#         return instance
#
#     def to_representation(self, instance):
#         data=super().to_representation(instance)
#         data['group']='N71'
#         return data
#
# class ProductsSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     product_name = serializers.CharField(max_length=50)
#     unit_price = serializers.IntegerField()
#     slug = serializers.SlugField(read_only=True)
#
#     supplier = serializers.PrimaryKeyRelatedField(queryset=Suppliers.objects.all(),many=True)
#     category = serializers.PrimaryKeyRelatedField(queryset=Categories.objects.all(),many=True)
#
#     def create(self, validated_data):
#         suppliers = validated_data.pop('supplier')
#         categories = validated_data.pop('category')
#
#         product = Products.objects.create(**validated_data)
#         product.supplier.set(suppliers)
#         product.category.set(categories)
#
#         return product
#
#     def update(self, instance, validated_data):
#         instance.product_name = validated_data.get('product_name', instance.product_name)
#         instance.unit_price = validated_data.get('unit_price', instance.unit_price)
#
#         if 'supplier' in validated_data:
#             instance.supplier.set(validated_data.get('supplier'))
#
#         if 'category' in validated_data:
#             instance.category.set(validated_data.get('category'))
#
#         instance.save()
#         return instance
#
# class SuppliersSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     company_name = serializers.CharField(max_length=100)
#     contact_title = serializers.CharField(max_length=100)
#     address = serializers.CharField(
#         max_length=255,
#         required=False,
#         allow_blank=True,
#         allow_null=True
#     )
#     city = serializers.CharField(
#         max_length=100,
#         required=False,
#         allow_blank=True,
#         allow_null=True
#     )
#     slug = serializers.SlugField(read_only=True)
#
#     def create(self, validated_data):
#         return Suppliers.objects.create(**validated_data)
#
#     def update(self, instance, validated_data):
#         instance.company_name = validated_data.get('company_name', instance.company_name)
#         instance.contact_title = validated_data.get('contact_title', instance.contact_title)
#         instance.address = validated_data.get('address', instance.address)
#         instance.city = validated_data.get('city', instance.city)
#         instance.save()
#         return instance

from rest_framework import serializers
from .models import *


# class CategorySerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     title = serializers.CharField(max_length=100)
#
#     def create(self, validated_data):
#         return Category.objects.create(**validated_data)
#
#     def update(self, instance, validated_data):
#         instance.title = validated_data.get('title', instance.title)
#         instance.save()
#         return instance
#
#     def validate_title(self,value):
#         first_char=value[0]
#         if first_char.isdigit() or first_char.islower():
#             raise serializers.ValidationError("group n71")
#         return value
#
# class NewsSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     title = serializers.CharField(max_length=100)
#     content = serializers.CharField(allow_blank=True, allow_null=True)
#     created_ed = serializers.DateTimeField(read_only=True)
#     updated_ed = serializers.DateTimeField(read_only=True)
#     photo = serializers.ImageField(required=False, allow_null=True)
#     is_bool = serializers.BooleanField(default=False)
#     category = serializers.PrimaryKeyRelatedField(
#         queryset=Category.objects.all()
#     )
#     views = serializers.IntegerField()
#
#     def create(self, validated_data):
#         full_name="Nasrullayev Fathulla"
#         validated_data['title']=(
#             f"{validated_data['title']} - {full_name}"
#         )
#         return News.objects.create(**validated_data)
#
#     def update(self, instance, validated_data):
#         instance.title = validated_data.get('title', instance.title)
#         instance.content = validated_data.get('content', instance.content)
#         instance.photo = validated_data.get('photo', instance.photo)
#         instance.is_bool = validated_data.get('is_bool', instance.is_bool)
#         instance.category = validated_data.get('category', instance.category)
#         instance.views = validated_data.get('views', instance.views)
#         instance.save()
#         return instance
#
#     def validate_title(self,value):
#         if re.search(r'\d',value):
#             raise serializers.ValidationError(
#                 "Title da raqam bolsihi mumkin emas"
#             )
#         return value
#
#     def to_representation(self, instance):
#         data=super().to_representation(instance)
#         data['full_name']="Nasrullayev Fathulla"
#         return data

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'


class MovieSerializer(serializers.ModelSerializer):
    actor = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Actor.objects.all()
    )

    class Meta:
        model = Movie
        fields = '__all__'


class CommentMovieSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = CommentMovie
        fields = ['id', 'movie', 'author', 'title']

# class ActionSerializer(serializers.Serializer):
#     actor_id=serializers.IntegerField()