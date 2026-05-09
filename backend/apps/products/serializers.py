from rest_framework import serializers

from .models import Product, ProductCategory


class ProductCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = ("id", "name", "slug", "sort")


class ProductListSerializer(serializers.ModelSerializer):
    category = ProductCategorySerializer(read_only=True)
    cover_image = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "slug",
            "summary",
            "cover_image",
            "is_published",
            "sort",
            "category",
        )

    def get_cover_image(self, obj):
        request = self.context.get("request")
        if not obj.cover_image:
            return ""
        url = obj.cover_image.url
        return request.build_absolute_uri(url) if request else url


class ProductDetailSerializer(serializers.ModelSerializer):
    category = ProductCategorySerializer(read_only=True)
    cover_image = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "slug",
            "summary",
            "description",
            "specs",
            "cover_image",
            "is_published",
            "sort",
            "category",
        )

    def get_cover_image(self, obj):
        request = self.context.get("request")
        if not obj.cover_image:
            return ""
        url = obj.cover_image.url
        return request.build_absolute_uri(url) if request else url


class ProductCategoryManageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = ("id", "name", "slug", "sort", "is_active")


class ProductManageSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(
        source="category",
        queryset=ProductCategory.objects.all(),
        write_only=True,
    )
    category = ProductCategorySerializer(read_only=True)
    cover_image = serializers.SerializerMethodField(read_only=True)
    cover_image_file = serializers.ImageField(write_only=True, required=False, allow_null=True)

    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "slug",
            "summary",
            "description",
            "specs",
            "cover_image",
            "cover_image_file",
            "is_published",
            "sort",
            "category",
            "category_id",
        )

    def get_cover_image(self, obj):
        request = self.context.get("request")
        if not obj.cover_image:
            return ""
        url = obj.cover_image.url
        return request.build_absolute_uri(url) if request else url

    def create(self, validated_data):
        file_obj = validated_data.pop("cover_image_file", None)
        instance = super().create(validated_data)
        if file_obj is not None:
            instance.cover_image = file_obj
            instance.save(update_fields=["cover_image", "updated_at"])
        return instance

    def update(self, instance, validated_data):
        file_obj = validated_data.pop("cover_image_file", None)
        instance = super().update(instance, validated_data)
        if file_obj is not None:
            instance.cover_image = file_obj
            instance.save(update_fields=["cover_image", "updated_at"])
        return instance


