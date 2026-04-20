from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from .models import Transaction, Category
from .serializers import TransactionSerializer, CategorySerializer

from .services.transactions import (
    get_stats,
    get_stats_by_category,
    get_stats_by_month
)


class TransactionViewSet(ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ["type", "category"]
    search_fields = ["description"]

    def get_queryset(self):
        qs = Transaction.objects.filter(owner=self.request.user)\
            .select_related("category")
        return self.apply_date_filters(qs)

    def apply_date_filters(self, queryset):
        date_from = self.request.query_params.get("date_from")
        date_to = self.request.query_params.get("date_to")

        if date_from:
            queryset = queryset.filter(date__gte=date_from)

        if date_to:
            queryset = queryset.filter(date__lte=date_to)

        return queryset

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @action(detail=False, methods=["get"])
    def stats(self, request):
        qs = self.get_queryset()
        return Response(get_stats(qs))

    @action(detail=False, methods=["get"])
    def stats_by_category(self, request):
        qs = self.get_queryset()
        return Response(get_stats_by_category(qs))

    @action(detail=False, methods=["get"])
    def stats_by_month(self, request):
        qs = self.get_queryset()
        data = get_stats_by_month(qs)
        return Response(
            [
                {"month": item["month"].strftime("%Y-%m"), "total": item["total"]}
                for item in data
            ]
        )


class CategoryViewSet(ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
