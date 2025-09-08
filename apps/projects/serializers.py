from rest_framework import serializers
from django.utils.functional import cached_property
from django.db.models import Count
from django.db.models import F, Value, CharField
from django.db.models.functions import Concat
from .models import Project, ProjectAppeal
from utils.base import BaseSerializer
from apps.users.models import User
from apps.users.serializers import UserNameSerializers
from apps.interfaces.models import Api
from apps.tests.models import Case
from apps.reports.models import Report
from apps.envs.models import Module


class ProjectSerializer(BaseSerializer):
    url = serializers.CharField(required=False, allow_blank=True)
    user_names = serializers.SerializerMethodField()
    has_appeal = serializers.SerializerMethodField()
    env_number = serializers.SerializerMethodField()
    service_number = serializers.SerializerMethodField()
    plant_number = serializers.SerializerMethodField()
    module_number = serializers.SerializerMethodField()
    page_number = serializers.SerializerMethodField()
    element_number = serializers.SerializerMethodField()
    api_info = serializers.SerializerMethodField()
    step_number = serializers.SerializerMethodField()
    tag_number = serializers.SerializerMethodField()
    suite_number = serializers.SerializerMethodField()
    script_number = serializers.SerializerMethodField()
    report_number = serializers.SerializerMethodField()
    p_report_number = serializers.SerializerMethodField()
    # module_detail = serializers.SerializerMethodField()
    tag_info = serializers.SerializerMethodField()
    recent_test_result = serializers.SerializerMethodField()
    case_info = serializers.SerializerMethodField()
    suite_info = serializers.SerializerMethodField()

    def to_representation(self, instance):
        representation = super().to_representation(instance)

        # 判断是否是列表请求（通过context判断）
        request = self.context.get('request')
        if request and request.method == 'GET' and not request.parser_context.get('kwargs'):
            # 列表请求，移除role_info字段
            representation.pop('suite_info', None)
            representation.pop('case_info', None)
            representation.pop('recent_test_result', None)
            representation.pop('tag_info', None)
            representation.pop('api_info', None)
            representation.pop('p_report_number', None)
            representation.pop('report_number', None)
            representation.pop('script_number', None)
            representation.pop('suite_number', None)
            representation.pop('tag_number', None)
            representation.pop('step_number', None)


        return representation


    def get_suite_info(self, obj):
        x_data = []
        s_data = []
        f_data = []
        e_data = []
        obj.report_set.filter()
        last_report_obj = Report.objects.last()
        if last_report_obj:
            report_set = obj.report_set.filter(is_delete=False, suite=last_report_obj.suite)[:7]
            for report_obj in report_set:
                x_data.append(report_obj.create_time)
                s_time_data = [report_obj.create_time, round(report_obj.success_case_number / report_obj.all_case_number, 2) if report_obj.all_case_number else 0]
                f_time_data = [report_obj.create_time, round(report_obj.fail_case_number / report_obj.all_case_number, 2) if report_obj.all_case_number else 0]
                e_time_data = [report_obj.create_time, round(report_obj.error_case_number / report_obj.all_case_number, 2) if report_obj.all_case_number else 0]
                f_data.append(f_time_data)
                s_data.append(s_time_data)
                e_data.append(e_time_data)
            return {'x_data': x_data, 's_data': s_data, 'f_data': f_data, 'e_data': e_data}
        else:
            return {'x_data': [], 's_data': [], 'f_data': [], 'e_data': []}

    def get_tag_info(self, obj):
        result = Case.objects.all().filter(project=obj, is_delete=False, is_data_factory=False
                                           ).order_by().values('tag', 'tag__name').annotate(count=Count('tag'))
        tag_names = []
        tag_count = []
        for case_obj in result:
            tag_names.append(case_obj['tag__name'])
            tag_count.append(case_obj['count'])

        return {'tag_names': tag_names, 'tag_count': tag_count}

    # def get_module_detail(self, obj):
    #     result = Case.objects.all().filter(project=obj, is_delete=False, is_data_factory=False
    #                                        ).order_by().values('module', 'module__name',
    #                                                            'module__plant__name').annotate(count=Count('module'))
    #     for case_obj in result:
    #         case_obj['api_count'] = Case.objects.all().annotate(type_str=Concat(Value(",", output_field=CharField()),
    #                                                                             F("type"),
    #                                                                             Value(",", output_field=CharField()),
    #                                                                             output_field=CharField())). \
    #             filter(project=obj, is_delete=False, is_data_factory=False, module=case_obj['module'],
    #                    type_str__contains='API').count()
    #         case_obj['ui_count'] = case_obj['count'] - case_obj['api_count']
    #     return result

    def get_report_number(self, obj):
        return obj.report_set.filter(is_delete=False).count()

    def get_p_report_number(self, obj):
        return obj.locustreport_set.filter(is_delete=False).count()

    def get_script_number(self, obj):
        return obj.pythonscript_set.filter(is_delete=False).count()

    def get_suite_number(self, obj):
        return obj.suite_set.filter(is_delete=False).count()

    def get_tag_number(self, obj):
        return obj.tag_set.filter(is_delete=False).count()

    def get_step_number(self, obj):
        return obj.step_set.filter(is_delete=False).count()

    def get_case_info(self, obj):
        api_count = obj.case_set.annotate(
            type_str=Concat(Value(",", output_field=CharField()), F("type"),
                            Value(",", output_field=CharField()), output_field=CharField())  # 变成 ",type1,type2,"
        ).filter(
            type_str__contains='API',  # 确保精确匹配
            is_delete=False,
            is_data_factory=False,
            is_performance=False
        ).count()
        web_count = obj.case_set.annotate(
            type_str=Concat(Value(",", output_field=CharField()), F("type"),
                            Value(",", output_field=CharField()), output_field=CharField())  # 变成 ",type1,type2,"
        ).filter(
            type_str__contains='WEB_UI',  # 确保精确匹配
            is_delete=False,
            is_data_factory=False,
            is_performance=False
        ).count()
        app_count = obj.case_set.annotate(
            type_str=Concat(Value(",", output_field=CharField()), F("type"),
                            Value(",", output_field=CharField()), output_field=CharField())  # 变成 ",type1,type2,"
        ).filter(
            type_str__contains='APP_UI',  # 确保精确匹配
            is_delete=False,
            is_data_factory=False,
            is_performance=False
        ).count()
        f_num = obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=False).count()
        p_num = obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=True).count()
        return {
            'count': [f_num, p_num, api_count, web_count, app_count],
            'name': ['功能用例数', '性能用例数', 'API用例数', 'WEB UI用例数', 'APP UI用例数'],
            'case_type': [
                {'value': api_count, 'name': 'API'},
                {'value': web_count, 'name': 'WEB UI'},
                {'value': app_count, 'name': 'APP UI'},
            ],
            'test_case_type': [
                {'value': f_num, 'name': '功能测试用例'},
                {'value': p_num, 'name': '性能测试用例'},
            ]
        }

    def get_api_info(self, obj):
        api_count = Api.objects.all().filter(module__project=obj, is_delete=False).count()
        get_count = Api.objects.all().filter(module__project=obj, is_delete=False, method='GET').count()
        post_count = Api.objects.all().filter(module__project=obj, is_delete=False, method='POST').count()
        put_count = Api.objects.all().filter(module__project=obj, is_delete=False, method='PUT').count()
        delete_count = Api.objects.all().filter(module__project=obj, is_delete=False, method='DELETE').count()
        head_count = Api.objects.all().filter(module__project=obj, is_delete=False, method='HEAD').count()
        options_count = Api.objects.all().filter(module__project=obj, is_delete=False, method='OPTIONS').count()
        patch_count = Api.objects.all().filter(module__project=obj, is_delete=False, method='PATCH').count()
        service_stats = Api.objects.filter(is_delete=False, service__project=obj).values('service__name').annotate(
            api_count=Count('id')
        ).order_by('-api_count')

        # 提取服务名称和对应数量
        services = [item['service__name'] for item in service_stats]
        services.append('接口总数量')
        counts = [item['api_count'] for item in service_stats]
        counts.append(api_count)
        return {
            'api_count': api_count,
            'api_type': [
                {'value': get_count, 'name': 'GET'},
                {'value': post_count, 'name': 'POST'},
                {'value': put_count, 'name': 'PUT'},
                {'value': delete_count, 'name': 'DELETE'},
                {'value': head_count, 'name': 'HEAD'},
                {'value': options_count, 'name': 'OPTIONS'},
                {'value': patch_count, 'name': 'PATCH'},

            ],
            'services': services,
            'service_count': counts
        }

    def get_recent_test_result(self, obj):
        success_num = obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=False,
                                          recent_test_result=1).count()
        fail_num = obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=False,
                                       recent_test_result=2).count()
        error_num = obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=False,
                                        recent_test_result=3).count()
        no_run_num = obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=False,
                                         recent_test_result=4).count()
        return [
            {'value': success_num, 'name': '成功'},
            {'value': fail_num, 'name': '失败'},
            {'value': error_num, 'name': '错误'},
            {'value': no_run_num, 'name': '未执行'},
        ]

    def get_test_case_type(self, obj):
        f_num = obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=False).count()
        p_num = obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=True).count()
        return [
            {'value': f_num, 'name': '功能测试用例'},
            {'value': p_num, 'name': '性能测试用例'},
        ]

    def get_case_number(self, obj):
        return obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=False).count()

    def get_p_case_number(self, obj):
        return obj.case_set.filter(is_delete=False, is_data_factory=False, is_performance=True).count()

    def get_interface_number(self, obj):
        return Api.objects.all().filter(module__project=obj, is_delete=False).count()

    def get_element_number(self, obj):
        return obj.element_set.filter(is_delete=False).count()

    def get_page_number(self, obj):
        return obj.page_set.filter(is_delete=False).count()

    def get_module_number(self, obj):
        return obj.module_set.filter(is_delete=False).count()

    def get_plant_number(self, obj):
        return obj.plant_set.filter(is_delete=False).count()

    def get_service_number(self, obj):
        return obj.service_set.filter(is_delete=False).count()

    def get_env_number(self, obj):
        return obj.env_set.filter(is_delete=False).count()

    def get_user_names(self, obj):
        return User.objects.all().filter(project=obj, is_delete=False).values('id', 'username')

    def get_has_appeal(self, obj):
        appeals = ProjectAppeal.objects.all().filter(project=obj, is_delete=False,
                                                     user=self.context['request'].user.id)
        if appeals:
            return appeals[0].status
        return '未申请'

    class Meta:
        model = Project
        fields = '__all__'


class ProjectAppealSerializer(BaseSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    project_create_by = serializers.CharField(source='project.create_by', read_only=True)
    project_create_by_id = serializers.IntegerField(source='project.create_by_id', read_only=True)
    user_name = serializers.CharField(source='user.name', read_only=True)

    class Meta:
        model = ProjectAppeal
        fields = '__all__'
