from django_filters import NumberFilter
from django_filters.rest_framework import FilterSet
from .models import Task


class TaskFilters(FilterSet):
    created_month = NumberFilter(field_name="created", lookup_expr="month")
    created_day = NumberFilter(field_name="created", lookup_expr="day")


