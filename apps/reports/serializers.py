from utils.base import BaseSerializer
from apps.reports.models import Report, LocustReport

from rest_framework import serializers


class ReportSerializer(BaseSerializer):

    suite_name = serializers.CharField(source='suite.name', read_only=True)
    env_name = serializers.CharField(source='env.name', read_only=True)
    success_percent = serializers.SerializerMethodField()
    error_percent = serializers.SerializerMethodField()
    fail_percent = serializers.SerializerMethodField()
    modules = serializers.SerializerMethodField()
    tags = serializers.SerializerMethodField()

    def get_success_percent(self, obj):
        if obj.all_case_number:
            return round((obj.success_case_number / obj.all_case_number) * 100, 2)
        else:
            return 0

    def get_error_percent(self, obj):
        if obj.all_case_number:
            return round((obj.error_case_number / obj.all_case_number) * 100, 2)
        else:
            return 0

    def get_fail_percent(self, obj):
        if obj.all_case_number:
            return round((obj.fail_case_number / obj.all_case_number) * 100, 2)
        else:
            return 0

    def get_modules(self, obj):
        return obj.detail['module'].values()

    def get_tags(self, obj):
        return obj.detail['tag'].values()

    class Meta:
        model = Report
        fields = '__all__'


class LocustReportSerializer(BaseSerializer):
    case_name = serializers.CharField(source='case.name', read_only=True)
    env_name = serializers.CharField(source='env.name', read_only=True)
    user_name = serializers.CharField(source='user.username', read_only=True)
    start_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    end_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    test_process_name = serializers.CharField(source='get_test_process_display', read_only=True)

    class Meta:
        model = LocustReport
        fields = '__all__'
