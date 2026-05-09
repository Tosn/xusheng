from rest_framework.routers import DefaultRouter

from .views import (
    ProductCategoryManageViewSet,
    ProductCategoryViewSet,
    ProductManageViewSet,
    ProductViewSet,
)

router = DefaultRouter()
router.register("categories", ProductCategoryViewSet, basename="product-category")
router.register("manage-categories", ProductCategoryManageViewSet, basename="product-manage-category")
router.register("manage", ProductManageViewSet, basename="product-manage")
router.register("", ProductViewSet, basename="product")

urlpatterns = router.urls
