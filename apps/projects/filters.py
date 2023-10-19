from django_filters import rest_framework
from .models import Project


class ProjectFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')
    desc = rest_framework.CharFilter(lookup_expr='contains')
    leader = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = Project
        fields = ['name', 'desc', 'leader']


# class InterfaceFilter(rest_framework.FilterSet):
#     name = rest_framework.CharFilter(lookup_expr='contains')
#     url = rest_framework.CharFilter(lookup_expr='contains')
#     method = rest_framework.CharFilter(lookup_expr='exact')
#     type = rest_framework.CharFilter(lookup_expr='exact')
#     project = rest_framework.CharFilter(lookup_expr='exact')
#
#     class Meta:
#         model = Interface
#         fields = ['name', 'url', 'method', 'type', 'project']