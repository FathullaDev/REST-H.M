from django.urls import path

from app.views import *

urlpatterns=[
    path('category/',category_api),
    path('product/',product_api),
    path('supplier/',supplier_api),
]