from rest_framework import serializers
from .models import Product, Category


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ["id", "name", "image"]


class ProductSerializer(serializers.ModelSerializer):

    category = serializers.CharField(source="category.name")

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "discounted_price",
            "discount",
            "image",
            "category",
        ]


class ProductDetailSerializer(serializers.ModelSerializer):

    category = serializers.CharField(source="category.name")

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "discounted_price",
            "discount",
            "image",
            "category",
            "description",
        ]