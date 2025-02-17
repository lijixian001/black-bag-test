import copy
from utils.base import BaseSerializer
from rest_framework.validators import ValidationError
from apps.tests.models import Case, Step, CaseRunLog, Tag, CaseSteps
from apps.projects.models import Project

from rest_framework import serializers


class TagSerializer(BaseSerializer):

    class Meta:
        model = Tag
        fields = '__all__'


class TagNameSerializer(BaseSerializer):

    class Meta:
        model = Tag
        fields = ['name']


class CaseNameSerializer(BaseSerializer):

    class Meta:
        model = Case
        fields = ['name', 'id']


class CaseStepSerializer(BaseSerializer):
    id = serializers.IntegerField(required=False)

    class Meta:
        model = Step
        fields = ['id', 'create_time', 'update_time', 'desc', 'is_run', 'fail_is_rerun', 'type', 'keyword',
                  'update_by_name', 'create_by_name', 'is_delete']


class StepSerializer(BaseSerializer):
    id = serializers.IntegerField(required=False)
    service_name = serializers.CharField(source='service.name', read_only=True)
    step_params = serializers.JSONField(required=False)
    case_id = serializers.IntegerField(required=False)
    case_info = serializers.SerializerMethodField()

    class Meta:
        model = Step
        fields = ['id', 'create_time', 'update_time', 'desc', 'project', 'step_active_tab', 'is_run',
                  'fail_is_rerun', 'type', 'keyword', 'api_service', 'api_method', 'api_uri', 'api_headers',
                  'api_json', 'case_num', 'api_json_tree', 'api_data_tree', 'api_response_tree', 'api_response_type',
                  'api_json_type', 'api_data_type', 'case_info', 'com_step_type', 'is_delete',
                  'api_data', 'api_response', 'api_params', 'check', 'step_params', 'case_id',
                  'run_params', 'loop', 'until', 'func_params', 'service_name',
                  'update_by_name', 'create_by_name']

    def get_case_info(self, obj):
        case_step_obj_set = CaseSteps.objects.filter(step_id=obj.id, is_delete=False)
        case_obj_set = Case.objects.filter(id__in=[case_step_obj.case_id for case_step_obj in case_step_obj_set])
        case_serializer = CaseNameSerializer(case_obj_set, many=True)
        return case_serializer.data


class CaseSerializer(BaseSerializer):
    name = serializers.CharField(allow_blank=False, error_messages={'blank': "用例名称不能为空"})
    params = serializers.JSONField(required=False)
    # tag = serializers.CharField(many=True, read_only=True, source='tag')
    type = serializers.IntegerField(error_messages={'invalid': '用例类型不能为空'})
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)
    type_name = serializers.CharField(source='get_type_display', read_only=True)
    tag_name = TagNameSerializer(many=True, read_only=True, source='tag')
    step = serializers.ListSerializer(child=CaseStepSerializer(), required=False, read_only=True)

    class Meta:
        model = Case
        fields = '__all__'


class RunCaseSerializer(BaseSerializer):
    name = serializers.CharField(allow_blank=False, error_messages={'blank': "用例名称不能为空"})
    params = serializers.JSONField(required=False)
    # tag = serializers.CharField(many=True, read_only=True, source='tag')
    type = serializers.IntegerField(error_messages={'invalid': '用例类型不能为空'})
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)
    type_name = serializers.CharField(source='get_type_display', read_only=True)
    tag_name = TagNameSerializer(many=True, read_only=True, source='tag')
    step = serializers.ListSerializer(child=StepSerializer(), required=False, read_only=True)

    class Meta:
        model = Case
        fields = '__all__'

    # def create(self, validated_data):
    #     validated_data['create_by'] = self.context['user']
    #     validated_data['update_by'] = self.context['user']
    #     steps_data = validated_data.pop('step')
    #     tags_data = validated_data.pop('tag')
    #     case = Case.objects.create(**validated_data)
    #     case.tag.set(tags_data)
    #     for index, step_data in enumerate(steps_data):
    #         del step_data['id']
    #         step_params = step_data.pop('step_params')
    #         step_data['create_by'] = self.context['user']
    #         step_data['update_by'] = self.context['user']
    #         step_instance = Step.objects.create(**step_data)
    #         CaseSteps.objects.create(case=case, step=step_instance, step_index=index, step_params=step_params)
    #     return case

    # def update(self, instance, validated_data):
    #     # 获取更新之前的步骤ID列表
    #     step_ids = CaseSteps.objects.filter(case_id=instance.id).values_list('step_id', flat=True)
    #     step_ids = copy.copy(step_ids)
    #     validated_data['update_by'] = self.context['user']
    #     steps_data = validated_data.pop('step')  # 假设前端传递了更新后的步骤信息
    #     instance = super().update(instance, validated_data)  # 调用父类的update方法来更新Case实例
    #
    #     # 更新CaseSteps和Step实例
    #     update_step_ids = []
    #     for index, step_data in enumerate(steps_data):
    #         step_id = step_data['id']
    #         step_params = step_data.pop('step_params')
    #         step_data['update_by'] = self.context['user']
    #         if step_id == 0:
    #             del step_data['id']
    #             step_data['create_by'] = self.context['user']
    #             step_instance = Step.objects.create(**step_data)
    #             CaseSteps.objects.create(case=instance, step=step_instance, step_index=index, step_params=step_params)
    #         else:
    #             update_step_ids.append(step_id)
    #             Step.objects.filter(id=step_id, is_delete=False).update(**step_data)
    #             CaseSteps.objects.filter(case=instance, step=step_id, is_delete=False).update(step_index=index,
    #                                                                                           step_params=step_params)
    #
    #     # 删除没有被用例引用的测试步骤
    #     for step_id in step_ids:
    #         if step_id not in update_step_ids:
    #             case_ids = CaseSteps.objects.filter(step_id=step_id, is_delete=False).values_list('case_id', flat=True)
    #             case_ids = list(set(case_ids))
    #             # case_ids 长度=1说明该步骤只有这个测试用例引用了可以删除了
    #             if len(case_ids) == 1:
    #                 case_step = CaseSteps.objects.get(step_id=step_id, is_delete=False)
    #                 step = Step.objects.get(id=step_id, is_delete=False)
    #                 case_step.delete()
    #                 step.delete()
    #             else:
    #                 case_step = CaseSteps.objects.get(step_id=step_id, case_id=instance, is_delete=False)
    #                 case_step.delete()
    #     return instance


class CaseStepsSerializer(BaseSerializer):

    class Meta:
        model = CaseSteps
        fields = '__all__'


class CaseRunLogsSerializers(BaseSerializer):

    result_value = serializers.CharField(source='get_result_display', read_only=True)
    case_type = serializers.CharField(source='case.get_type_display', read_only=True)
    case_module = serializers.CharField(source='case.module.name', read_only=True)
    case_plant = serializers.CharField(source='case.module.plant.name', read_only=True)
    case_name = serializers.CharField(source='case.name', read_only=True)
    env_name = serializers.CharField(source='env.name', read_only=True)
    tag_name = TagNameSerializer(many=True, read_only=True, source='case.tag')

    class Meta:
        model = CaseRunLog
        fields = '__all__'
