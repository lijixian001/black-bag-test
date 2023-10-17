from django_filters import rest_framework

from .models import TestStep


class TestStepFilter(rest_framework.FilterSet):

    project = rest_framework.CharFilter(field_name='interface__project')
    scene = rest_framework.CharFilter(field_name='scenedata__scene')
    title = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = TestStep
        fields = ['scene', 'interface', 'project', 'title']