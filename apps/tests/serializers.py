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


class StepSerializer(BaseSerializer):
    id = serializers.IntegerField(required=False)
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    step_index = serializers.SerializerMethodField()

    class Meta:
        model = Step
        fields = '__all__'

        # fields = ['id', 'create_time', 'update_time', 'desc', 'project', 'step_active_tab', 'is_run',
        #           'fail_is_rerun', 'type', 'keyword', 'api_service', 'api_method', 'api_uri', 'api_headers',
        #           'api_json', 'step_index',
        #           'api_data', 'api_response', 'api_params', 'step_after', 'extract', 'check', 'step_params',
        #           'run_params', 'loop', 'until', 'func_params', 'module_name', 'plant_name', 'service_name',
        #           'update_by_name', 'create_by_name']

    def get_step_index(self, obj):
        # if self.context['suffix'] == 'List':
        #     return -1
        print(self.context['request'], 'view')
        print(obj.__dict__, 'dict')
        return 0


class CaseSerializer(BaseSerializer):
    name = serializers.CharField(allow_blank=False, error_messages={'blank': "用例名称不能为空"})
    # tag = serializers.CharField(many=True, read_only=True, source='tag')
    type = serializers.IntegerField(error_messages={'invalid': '用例类型不能为空'})
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)
    type_name = serializers.CharField(source='get_type_display', read_only=True)
    tag_name = TagNameSerializer(many=True, read_only=True, source='tag')
    step = serializers.ListSerializer(child=StepSerializer())
    # step = serializers.SerializerMethodField()

    class Meta:
        model = Case
        fields = '__all__'

    def get_step(self, obj):
        # 自定义方法来获取并序列化steps字段，保持与create方法中的处理逻辑一致
        steps = []
        case_steps = obj.casesteps_set.all().values()
        print(case_steps, 'steps')
        for case_step in case_steps:
            step_obj = dict()
            step_obj['step_index'] = case_step['step_index']
            step_obj.update(**StepSerializer(Step.objects.all().get(id=case_step['step_id'])).data)
            steps.append(step_obj)
        steps.sort(key=lambda x: x['step_index'])
        return steps

    def create(self, validated_data):
        validated_data['create_by'] = self.context['user']
        validated_data['update_by'] = self.context['user']
        steps_data = validated_data.pop('step')
        tags_data = validated_data.pop('tag')
        case = Case.objects.create(**validated_data)
        case.tag.set(tags_data)
        for index, step_data in enumerate(steps_data):
            del step_data['id']
            step_instance = Step.objects.create(**step_data)
            CaseSteps.objects.create(case=case, step=step_instance, step_index=index)
        return case

    def update(self, instance, validated_data):
        validated_data['update_by'] = self.context['user']
        steps_data = validated_data.pop('step')  # 假设前端传递了更新后的步骤信息
        instance = super().update(instance, validated_data)  # 调用父类的update方法来更新Case实例

        # 更新CaseSteps和Step实例（此处仅为示例，具体实现需根据业务逻辑调整）
        # 您可能需要先删除所有现有的CaseSteps实例，然后根据新的steps_data重新创建它们
        for index, step_data in enumerate(steps_data):
            step_id = step_data['id']
            Step.objects.filter(id=step_id).update(**step_data)
            CaseSteps.objects.filter(case=instance, step=step_id).update(step_index=index)

        return instance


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
    tag_name = TagNameSerializer(many=True, read_only=True, source='case.tag')

    class Meta:
        model = CaseRunLog
        fields = '__all__'
