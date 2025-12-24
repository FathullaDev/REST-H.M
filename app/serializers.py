from rest_framework import serializers

from app.models import *

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model =Categories
        fields="__all__"

class ProductsSerializer(serializers.ModelSerializer):
    class Meta:
        model=Products
        fields="__all__"

class SuppliersSerializer(serializers.ModelSerializer):
    class Meta:
        model=Suppliers
        fields="__all__"