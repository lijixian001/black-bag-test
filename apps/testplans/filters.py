from django_filters import rest_framework

from .models import TestStep


class TestStepFilter(rest_framework.FilterSet):

    scene = rest_framework.CharFilter(field_name='scenedata__scene')

    class Meta:
        model = TestStep
        fields = ['scene', 'interface']