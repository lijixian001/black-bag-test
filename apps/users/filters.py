from django_filters import rest_framework
from apps.users.models import Permission, Role


class PermissionFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')
    path = rest_framework.CharFilter(lookup_expr='contains')
    icon = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = Permission
        fields = '__all__'


class RoleFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = Role
        fields = '__all__'