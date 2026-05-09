from rest_framework import filters, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Product, ProductCategory
from .serializers import (
    ProductCategorySerializer,
    ProductDetailSerializer,
    ProductListSerializer,
    ProductManageSerializer,
    ProductCategoryManageSerializer,
)


class ProductCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProductCategory.objects.filter(is_active=True)
    serializer_class = ProductCategorySerializer
    permission_classes = (AllowAny,)
    filter_backends = (filters.OrderingFilter,)
    ordering_fields = ("sort", "id")
    ordering = ("sort", "id")


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = (AllowAny,)
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ("name", "summary")
    ordering_fields = ("sort", "id", "created_at")
    ordering = ("sort", "-id")
    lookup_field = "slug"

    def get_queryset(self):
        queryset = Product.objects.select_related("category").filter(is_published=True)
        category_slug = self.request.query_params.get("category")
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        return queryset

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ProductDetailSerializer
        return ProductListSerializer


class ProductCategoryManageViewSet(viewsets.ModelViewSet):
    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategoryManageSerializer
    permission_classes = (IsAuthenticated,)
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ("name", "slug")
    ordering_fields = ("sort", "id")
    ordering = ("sort", "id")


class ProductManageViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("category").all()
    serializer_class = ProductManageSerializer
    permission_classes = (IsAuthenticated,)
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ("name", "slug", "summary")
    ordering_fields = ("sort", "id", "created_at")
    ordering = ("sort", "-id")
