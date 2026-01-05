from django.urls import path, include
from rest_framework.authtoken import views

from app.views import *
from django.urls import re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework.routers import DefaultRouter

# schema_view = get_schema_view(
#    openapi.Info(
#       title="Snippets API",
#       default_version='v1',
#       description="Test description",
#       terms_of_service="https://www.google.com/policies/terms/",
#       contact=openapi.Contact(email="contact@snippets.local"),
#       license=openapi.License(name="BSD License"),
#    ),
#    public=True,
#    permission_classes=(permissions.AllowAny,),
# )
router = DefaultRouter()
router.register('actors', ActorViewSet)
router.register('movies', MovieViewSet)
router.register('comments', CommentMovieViewSet)

urlpatterns=[
    path('', include(router.urls)),
    # path('swagger.<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    # path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    # path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('api-tojen-auth/',views.obtain_auth_token),
]
    # path('category/',category_api),
    # path('product/',product_api),
    # path('supplier/',supplier_api),
    # path('categories/<slug:slug>/',categories_detail_view),
    # path('suppliers/<slug:slug>/',suppliers_detail_view),
    # path('products/<slug:slug>/',products_detail_view),
    # path('category/',CategoryApi.as_view()),
    # path('category/<int:pk>/',CategoryDetailApi.as_view())
    # path('news/<int:pk>/',NewsDetailAPI.as_view()),
    # path('category/<int:pk>/',CatsDetailAPI.as_view()),
    # path('news/', NewsDetailAPI.as_view()),
    # path('category/', CatsDetailAPI.as_view()),
