from django_filters import rest_framework

from apps.envs.models import Env, Service


class EnvFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = Env
        fields = '__all__'


class ServiceFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = Service
        fields = '__all__'
