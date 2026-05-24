import json
import time

from utils.base import BaseSerializer
# from django_celery_beat.models import PeriodicTask, CrontabSchedule
from rest_framework.validators import ValidationError
from rest_framework.serializers import ModelSerializer
from apps.suites.models import Suite, CrontabTask, TestPlanFuncCase, TestPlan, TestPlanFuncCaseComment
from apps.tests.models import Case, FuncCase
from apps.tests.serializers import CaseSerializer, FuncCaseSerializer
from rest_framework import serializers


class TestPlanFuncCaseCommentSerializer(BaseSerializer):
    comment_by_name = serializers.CharField(source='comment_by.username', read_only=True)
    comment_by_id = serializers.IntegerField(source='comment_by.id', read_only=True)

    class Meta:
        model = TestPlanFuncCaseComment
        fields = '__all__'

    def create(self, validated_data):
        validated_data['comment_by'] = self.context['user']
        return super().create(validated_data)


class TestPlanFuncCaseSerializer(BaseSerializer):
    func_case_name = serializers.CharField(source='func_case.name', read_only=True)
    func_case_detail = FuncCaseSerializer(source='func_case', read_only=True)
    func_case_tag_names = serializers.SerializerMethodField()
    added_by_name = serializers.CharField(source='added_by.username', read_only=True)
    added_by_id = serializers.IntegerField(source='added_by.id', read_only=True)
    executed_by_name = serializers.CharField(source='executed_by.username', read_only=True)
    executed_by_id = serializers.IntegerField(source='executed_by.id', read_only=True)
    exec_status_name = serializers.CharField(source='get_exec_status_display', read_only=True)
    comments = TestPlanFuncCaseCommentSerializer(many=True, read_only=True)

    class Meta:
        model = TestPlanFuncCase
        fields = '__all__'

    def get_func_case_tag_names(self, obj):
        return [tag.name for tag in obj.func_case.tag.all()]

    def validate(self, attrs):
        test_plan = attrs.get('test_plan')
        func_case = attrs.get('func_case')

        if test_plan and func_case and self.instance is None:
            existing = TestPlanFuncCase.objects.filter(
                test_plan=test_plan,
                func_case=func_case,
                is_delete=False
            ).first()

            if existing:
                raise serializers.ValidationError('该测试计划中已存在此用例')

        return attrs

    def create(self, validated_data):
        validated_data['added_by'] = self.context['user']
        return super().create(validated_data)


class TestPlanSerializer(BaseSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    status = serializers.SerializerMethodField()
    status_name = serializers.SerializerMethodField()
    pass_rate = serializers.SerializerMethodField()
    passed_count = serializers.SerializerMethodField()
    failed_count = serializers.SerializerMethodField()
    not_executed_count = serializers.SerializerMethodField()
    postponed_count = serializers.SerializerMethodField()
    total_count = serializers.SerializerMethodField()

    class Meta:
        model = TestPlan
        fields = '__all__'

    def _get_case_stats(self, obj):
        cases = obj.test_plan_func_cases.filter(is_delete=False)
        return {
            'total': cases.count(),
            'not_executed': cases.filter(exec_status=TestPlanFuncCase.ExecStatus.NOT_EXECUTED).count(),
            'postponed': cases.filter(exec_status=TestPlanFuncCase.ExecStatus.POSTPONED).count(),
            'passed': cases.filter(exec_status=TestPlanFuncCase.ExecStatus.PASSED).count(),
            'failed': cases.filter(exec_status=TestPlanFuncCase.ExecStatus.FAILED).count()
        }

    def get_status(self, obj):
        stats = self._get_case_stats(obj)
        if stats['total'] == 0 or stats['not_executed'] == stats['total']:
            return 1
        elif stats['not_executed'] == 0:
            return 3
        else:
            return 2

    def get_status_name(self, obj):
        status = self.get_status(obj)
        status_map = {1: '未开始', 2: '进行中', 3: '已完成'}
        return status_map.get(status, '未知')

    def get_pass_rate(self, obj):
        stats = self._get_case_stats(obj)
        if stats['total'] == 0:
            return 0
        return round(stats['passed'] / stats['total'] * 100, 2)

    def get_passed_count(self, obj):
        return self._get_case_stats(obj)['passed']

    def get_failed_count(self, obj):
        return self._get_case_stats(obj)['failed']

    def get_not_executed_count(self, obj):
        return self._get_case_stats(obj)['not_executed']

    def get_postponed_count(self, obj):
        return self._get_case_stats(obj)['postponed']

    def get_total_count(self, obj):
        return self._get_case_stats(obj)['total']


class SuiteSerializer(BaseSerializer):
    type_name = serializers.CharField(source='get_type_display', read_only=True)
    auto_cases = serializers.PrimaryKeyRelatedField(queryset=Case.objects.all(), many=True, required=False)
    auto_cases_detail = CaseSerializer(source='auto_cases', many=True, read_only=True)
    func_cases = serializers.PrimaryKeyRelatedField(queryset=FuncCase.objects.all(), many=True, required=False)
    func_cases_detail = FuncCaseSerializer(source='func_cases', many=True, read_only=True)

    class Meta:
        model = Suite
        fields = '__all__'


class CrontabTaskSerializer(BaseSerializer):
    suite_name = serializers.CharField(source='suite.name', read_only=True)
    env_name = serializers.CharField(source='env.name', read_only=True)
    periodic_task_name = serializers.CharField(source='periodic_task.name', read_only=True)

    class Meta:
        model = CrontabTask
        fields = '__all__'

    def validate_crontab(self, value):
        value = value.strip()
        if len(value.split(' ')) != 5:
            raise ValidationError('定时策略格式不正确')
        return value

    def get_periodic_task(self):

        if self.periodic_task:
            return self.periodic_task

    # def get_crontab(self, crontab_value):
    #     minute, hour, day_of_week, day_of_month, month_of_year = crontab_value.split(' ')
    #     queryset = CrontabSchedule.objects.filter(
    #         minute=minute,
    #         hour=hour,
    #         day_of_week=day_of_week,
    #         day_of_month=day_of_month,
    #         month_of_year=month_of_year,
    #     )
    #     if queryset:
    #         crontab = queryset.first()
    #     else:
    #         crontab = CrontabSchedule.objects.create(
    #             minute=minute,
    #             hour=hour,
    #             day_of_week=day_of_week,
    #             day_of_month=day_of_month,
    #             month_of_year=month_of_year,
    #         )
    #     return crontab

    def get_kwargs(self, validated_data):
        return {
            'suite_id': validated_data['suite'] if isinstance(validated_data['suite'], int) else validated_data[
                'suite'].id,
            'env_id': validated_data['env'] if isinstance(validated_data['env'], int) else validated_data['env'].id,
            'user_id': self.context['user'].id,
            'is_async': validated_data['is_async'],
            'report_name': validated_data['desc'],
            'count': validated_data['count']
        }

    def create(self, validated_data):
        instance = super().create(validated_data)
        name = str(time.time()) + '_' + str(self.context['user'].id)

        # instance.periodic_task = PeriodicTask.objects.create(name=name,
        #                                                      crontab=self.get_crontab(validated_data['crontab']),
        #                                                      enabled=validated_data['enabled'],
        #                                                      task='core.run_case.run_suite',
        #                                                      kwargs=json.dumps(self.get_kwargs(validated_data)))
        instance.save()
        return instance

    # def update(self, instance, validated_data):
    #     instance = super().update(instance, validated_data)
    #     periodic_task_obj = PeriodicTask.objects.get(id=validated_data['periodic_task'].id)
    #     periodic_task_obj.kwargs = json.dumps(self.get_kwargs(validated_data))
    #     periodic_task_obj.enabled = validated_data['enabled']
    #     periodic_task_obj.crontab = self.get_crontab(validated_data['crontab'])
    #     periodic_task_obj.save()
    #     return instance


