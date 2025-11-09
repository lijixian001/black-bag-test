from django_filters import rest_framework
from django.db.models.expressions import RawSQL

from apps.tests.models import Case, Step, CaseRunLog, Tag


class CaseFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')
    module = rest_framework.BaseInFilter(lookup_expr='in')
    tag = rest_framework.BaseInFilter(lookup_expr='in')
    # type = rest_framework.CharFilter(method='filter_type', field_name='type')
    #
    # def filter_type(self, queryset, name, value):
    #     return queryset.filter(type__contains=[value])

    class Meta:
        model = Case
        fields = ['name', 'module', 'tag', 'project', 'is_data_factory', 'recent_test_result',
                  'create_by', 'update_by', 'is_performance']


class TagFilter(rest_framework.FilterSet):
    name = rest_framework.CharFilter(lookup_expr='contains')

    class Meta:
        model = Tag
        fields = '__all__'


class StepFilter(rest_framework.FilterSet):
    desc = rest_framework.CharFilter(lookup_expr='contains')


    class Meta:
        model = Step
        fields = ['desc', 'type', 'project', 'create_by', 'update_by']


class CaseRunLogsFilter(rest_framework.FilterSet):
    result = rest_framework.BaseInFilter(lookup_expr='in')
    module = rest_framework.BaseInFilter(field_name='case__module', lookup_expr='in')
    plant = rest_framework.BaseInFilter(field_name='case__module__plant', lookup_expr='in')
    tag = rest_framework.BaseInFilter(field_name='case__tag', lookup_expr='in')



    class Meta:
        model = CaseRunLog
        fields = ['id', 'case', 'report', 'is_data_factory', 'result', 'module', 'plant', 'tag', 'create_by', 'case_name']
