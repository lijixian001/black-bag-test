from django_filters import rest_framework

from apps.interfaces.models import Api, ApiMock


class ApiFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')
    project = rest_framework.CharFilter(field_name='service__project')
    module = rest_framework.BaseInFilter(lookup_expr='in')

    class Meta:
        model = Api
        fields = ['name', 'project', 'url', 'method', 'service', 'module', 'create_by', 'update_by']


class ApiMockFilter(rest_framework.FilterSet):
    class Meta:
        model = ApiMock
        fields = ['api']
