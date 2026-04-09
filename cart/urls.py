from django.urls import path
from .views import (
    CartAPIView,
    AddToCartAPIView,
    CartItemDetailAPIView,
    CartSummaryAPIView
)

urlpatterns = [

    path("", CartAPIView.as_view()),

    path("add/", AddToCartAPIView.as_view()),

    path("items/<int:itemId>/", CartItemDetailAPIView.as_view()),

    path("summary/", CartSummaryAPIView.as_view()),
]