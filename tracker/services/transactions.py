from django.db.models import Sum, Case, When, Q, F, DecimalField
from django.db.models.functions import TruncMonth


def get_stats(qs):
    result = qs.aggregate(
        total_income=Sum("amount", filter=Q(type="income")),
        total_expense=Sum("amount", filter=Q(type="expense")),
    )

    income = result["total_income"] or 0
    expense = result["total_expense"] or 0

    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense,
    }


def get_stats_by_category(qs):
    return (
        qs.values("category__name", "type")
        .annotate(
            total=Sum(
                Case(
                    When(type="income", then=F("amount")),
                    When(type="expense", then=-F("amount")),
                    output_field=DecimalField(),
                )
            )
        )
        .order_by("-total")
    )

def get_stats_by_month(qs):
    return (
        qs.annotate(month=TruncMonth("date"))
        .values("month")
        .annotate(
            total=Sum(
                Case(
                    When(type="income", then=F("amount")),
                    When(type="expense", then=-F("amount")),
                    output_field=DecimalField(),
                )
            )
        )
        .order_by("month")
    )
