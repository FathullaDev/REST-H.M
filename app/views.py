from django.shortcuts import render, get_object_or_404
import json
import os

from rest_framework import status
from rest_framework.decorators import api_view,action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.status import HTTP_201_CREATED, HTTP_404_NOT_FOUND, HTTP_400_BAD_REQUEST
from drf_yasg.utils import swagger_auto_schema
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from app.models import *
from app.serializers import *

# @api_view(['GET', 'POST'])
# def category_api(request):
#     if request.method == 'GET':
#         category = Categories.objects.all()
#         serializer = CategorySerializer(category, many=True)
#         return Response(data=serializer.data, status=status.HTTP_200_OK)
#
#     elif request.method == 'POST':
#         serializer = CategorySerializer(data=request.data)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#
#
# @api_view(['GET', 'POST'])
# def product_api(request):
#     if request.method == 'GET':
#         product = Products.objects.all()
#         serializer = ProductsSerializer(product)
#         return Response(data=serializer.data, status=status.HTTP_200_OK)
#
#     elif request.method == 'POST':
#         serializer = ProductsSerializer(data=request.data)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#
#
# @api_view(['GET', 'POST'])
# def supplier_api(request):
#     if request.method == 'GET':
#         supplier = Suppliers.objects.all()
#         serializer = SuppliersSerializer(supplier)
#         return Response(data=serializer.data, status=status.HTTP_200_OK)
#
#     elif request.method == 'POST':
#         serializer = SuppliersSerializer(data=request.data)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#
# @api_view(['GET','PUT','DELETE','PATCH'])
# def categories_detail_view(request, slug):
#     response={"success":True}
#     try:
#         category=Categories.objects.get(slug=slug)
#     except Categories.DoesNotExist:
#         response["success"]=False
#         response["detail"] = "Category does not exists"
#         return Response(data=response,status=status.HTTP_404_NOT_FOUND)
#
#     if request.method =="GET":
#         serializer = CategorySerializer(category)
#         response["data"]=serializer.data
#         return Response(data=response,status=status.HTTP_200_OK)
#
#     elif request.method=="PUT":
#         serializer=CategorySerializer(category,data=request.data)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             response['data']=serializer.data
#             return Response(data=response,status=status.HTTP_202_ACCEPTED)
#
#     elif request.method=="PATCH":
#         serializer=CategorySerializer(category,data=request.data,partial=True)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             response["data"]=serializer.data
#             return Response(data=response,status=status.HTTP_202_ACCEPTED)
#
#     elif request.method == "DELETE":
#         category.delete()
#         response["detail"] = "Category deleted successfully"
#         return Response(data=response, status=status.HTTP_204_NO_CONTENT)
#
# @api_view(['GET','PUT','DELETE','PATCH'])
# def suppliers_detail_view(request, slug):
#     response={"success":True}
#     try:
#         supplier=Suppliers.objects.get(slug=slug)
#     except Suppliers.DoesNotExist:
#         response['success']=False
#         response['detail']="Supplier does not exists"
#         return Response(data=response,status=status.HTTP_404_NOT_FOUND)
#
#     if request.method=='GET':
#         serializer=SuppliersSerializer(supplier)
#         response['data']=serializer.data
#         return Response(data=response, status=status.HTTP_200_OK)
#
#     elif request.method=='PUT':
#         serializer=SuppliersSerializer(supplier,data=request.data)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             response['data']=serializer.data
#             return Response(data=response,status=status.HTTP_202_ACCEPTED)
#
#     elif request.method=='PATCH':
#         serializer=SuppliersSerializer(supplier,data=request.data,partical=True)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             response['data']=serializer.data
#             return Response(data=response,status=status.HTTP_202_ACCEPTED)
#
#     elif request.method=='DELETE':
#         supplier.delete()
#         response["detail"] = "Supplier deleted successfully"
#         return Response(data=response, status=status.HTTP_204_NO_CONTENT)
#
# @api_view(['GET','PUT','DELETE','PATCH'])
# def products_detail_view(request, slug):
#     response={"success":True}
#     try:
#         product=Suppliers.objects.get(slug=slug)
#     except Products.DoesNotExist:
#         response['success']=False
#         response['detail']="Product does not exists"
#         return Response(data=response,status=status.HTTP_404_NOT_FOUND)
#
#     if request.method=='GET':
#         serializer=ProductsSerializer(product)
#         response['data']=product.data
#         return Response(data=response, status=status.HTTP_200_OK)
#
#     elif request.method=='PUT':
#         serializer=ProductsSerializer(product,data=request.data)
#         if product.is_valid(raise_exception=True):
#             product.save()
#             response['data']=serializer.data
#             return Response(data=response,status=status.HTTP_202_ACCEPTED)
#
#     elif request.method=='PATCH':
#         serializer=ProductsSerializer(product,data=request.data,partical=True)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             response['data']=serializer.data
#             return Response(data=response,status=status.HTTP_202_ACCEPTED)
#
#     elif request.method=='DELETE':
#         product.delete()
#         response["detail"] = "Product deleted successfully"
#         return Response(data=response, status=status.HTTP_204_NO_CONTENT)



# class CategoryApi(APIView):
#     @swagger_auto_schema(request_body=CategorySerializer)
#     def post(self, request):
#         serializer = CategorySerializer(data=request.data)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#     def get(self,request):
#         category = Categories.objects.all()
#         serializer = CategorySerializer(category, many=True)
#         return Response(data=serializer.data, status=status.HTTP_200_OK)

# class CategoryDetailApi(APIView):
#     def get(self,request,pk):
#         category=get_object_or_404(Categories,pk=pk)
#         serializer=CategorySerializer(category)
#         return Response(data=serializer.data,status=status.HTTP_200_OK)
#
#     @swagger_auto_schema(request_body=CategorySerializer)
#     def put(self,request,pk):
#         category=get_object_or_404(Categories,pk=pk)
#         serializer=CategorySerializer(instance=category,data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#
#     @swagger_auto_schema(request_body=CategorySerializer)
#     def patch(self,request,pk):
#         category=get_object_or_404(Categories,pk=pk)
#         serializer=CategorySerializer(category,data=request.data,partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(data=serializer.data, status=status.HTTP_201_CREATED)
#
#     def delete(self, request, pk):
#         category = get_object_or_404(Categories, pk=pk)
#         category.delete()
#         return Response(
#             {"detail": "Category deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT
#         )
#
# class ProductDetailApi(APIView):
#
#     def get(self, request, pk):
#         product = get_object_or_404(Products, pk=pk)
#         serializer = ProductsSerializer(product)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     @swagger_auto_schema(request_body=ProductsSerializer)
#     def put(self, request, pk):
#         product = get_object_or_404(Products, pk=pk)
#         serializer = ProductsSerializer(product, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     @swagger_auto_schema(request_body=ProductsSerializer)
#     def patch(self, request, pk):
#         product = get_object_or_404(Products, pk=pk)
#         serializer = ProductsSerializer(product, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     def delete(self, request, pk):
#         product = get_object_or_404(Products, pk=pk)
#         product.delete()
#         return Response(
#             {"detail": "Product deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT
#         )
#
# class SupplierDetailApi(APIView):
#
#     def get(self, request, pk):
#         supplier = get_object_or_404(Suppliers, pk=pk)
#         serializer = SuppliersSerializer(supplier)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     @swagger_auto_schema(request_body=SuppliersSerializer)
#     def put(self, request, pk):
#         supplier = get_object_or_404(Suppliers, pk=pk)
#         serializer = SuppliersSerializer(supplier, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     @swagger_auto_schema(request_body=SuppliersSerializer)
#     def patch(self, request, pk):
#         supplier = get_object_or_404(Suppliers, pk=pk)
#         serializer = SuppliersSerializer(supplier, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     def delete(self, request, pk):
#         supplier = get_object_or_404(Suppliers, pk=pk)
#         supplier.delete()
#         return Response(
#             {"detail": "Supplier deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT
#         )

# class NewsDetailAPI(APIView):
#
#     def get(self, request, pk):
#         new = get_object_or_404(News, pk=pk)
#         serializer = NewsSerializer(new)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     @swagger_auto_schema(request_body=NewsSerializer)
#     def post(self, request):
#         serializer = NewsSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     @swagger_auto_schema(request_body=NewsSerializer)
#     def put(self, request, pk):
#         new = get_object_or_404(News, pk=pk)
#         serializer = NewsSerializer(new, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     @swagger_auto_schema(request_body=NewsSerializer)
#     def patch(self, request, pk):
#         new = get_object_or_404(News, pk=pk)
#         serializer = NewsSerializer(new, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     def delete(self, request, pk):
#         new = get_object_or_404(News, pk=pk)
#         new.delete()
#         return Response(
#             {"detail": "New deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT
#         )
# class CatsDetailAPI(APIView):
#     def get(self, request, pk):
#         category = get_object_or_404(Category, pk=pk)
#         serializer = NewsSerializer(category)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     @swagger_auto_schema(request_body=CategorySerializer)
#     def post(self, request):
#         serializer = CategorySerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     @swagger_auto_schema(request_body=CategorySerializer)
#     def put(self, request, pk):
#         category = get_object_or_404(News, pk=pk)
#         serializer = CategorySerializer(category, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     @swagger_auto_schema(request_body=CategorySerializer)
#     def patch(self, request, pk):
#         category = get_object_or_404(Category, pk=pk)
#         serializer = CategorySerializer(category, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     def delete(self, request, pk):
#         category = get_object_or_404(Category, pk=pk)
#         category.delete()
#         return Response(
#             {"detail": "Category deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT
#         )

# class NewsModelViewSet(ModelViewSet):
#     queryset=News.objects.all()
#     serializer_class = NewsSerializer
#
# class CategoryModelViewSet(ModelViewSet):
#     queryset=Category.objects.all()
#     serializer_class = CategorySerializer

class ActorViewSet(ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer


class MovieViewSet(ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer


class CommentMovieViewSet(ModelViewSet):
    queryset = CommentMovie.objects.all()
    serializer_class = CommentMovieSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CommentMovie.objects.filter(author=self.request.user)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)