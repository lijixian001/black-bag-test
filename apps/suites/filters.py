from django_filters import rest_framework

from apps.suites.models import Suite


class SuiteFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = Suite
        fields = ['name', 'project']