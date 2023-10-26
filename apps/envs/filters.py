from django_filters import rest_framework

from apps.envs.models import Env


class EnvFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = Env
        fields = '__all__'
