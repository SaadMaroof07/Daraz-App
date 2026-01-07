import django_filters
from app import models

class ItemFilter(django_filters.FilterSet):
    # Category exact match
    category = django_filters.NumberFilter(field_name='category', lookup_expr='exact')

    # Price range filters
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')

    # Product name search (case-insensitive contains)
    name = django_filters.CharFilter(field_name='product_name', lookup_expr='icontains')

    class Meta:
        model = models.Item
        fields = ['category', 'min_price', 'max_price', 'name']
