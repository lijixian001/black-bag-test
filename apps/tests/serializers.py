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


# class StepSerializer(BaseSerializer):
#     module_name = serializers.CharField(source='module.name', read_only=True)
#     plant_name = serializers.CharField(source='module.plant.name', read_only=True)
#
#     class Meta:
#         model = Step
#         fields = '__all__'


# class CaseStepsSerializer(serializers.ModelSerializer):
#     step = StepSerializer()  # 嵌套StepSerializer以序列化Step的详细信息
#     step_index = serializers.IntegerField(read_only=True)
#
#     class Meta:
#         model = CaseSteps
#         fields = ['step', 'step_index']  # 您可以根据需要调整字段
#
#
# class CaseSerializer(serializers.ModelSerializer):
#     tag_name = TagNameSerializer(many=True, read_only=True, source='tag')
#
#     step = CaseStepsSerializer(many=True, source='casesteps_set')  # 使用source指向中间模型的关联管理器
#
#     class Meta:
#         model = Case
#         fields = '__all__'
#
#     def get_step(self, obj):
#         # 自定义方法来获取并序列化steps字段
#         steps = obj.casesteps_set.all()  # 获取与Case相关联的所有CaseSteps实例
#         serialized_steps = StepSerializer(steps, many=True).data  # 使用StepSerializer序列化这些实例
#         # 可选：对serialized_steps进行进一步处理，如添加索引或格式化数据
#         return serialized_steps
#
#     def create(self, validated_data):
#         print(validated_data, 'data')
#         steps_data = validated_data.pop('step', [])  # 假设前端传递的是步骤的详细信息列表
#         validated_data['create_by'] = self.context['user']
#         validated_data['update_by'] = self.context['user']
#         case = super().create(validated_data)  # 调用父类的create方法来创建Case实例
#
#         # 创建CaseSteps和Step实例，并建立它们之间的关系
#         for index, step_data in enumerate(steps_data):
#             step_instance, _ = Step.objects.get_or_create(**step_data)  # 尝试获取或创建Step实例
#             CaseSteps.objects.create(case=case, step=step_instance, step_index=index)
#
#         return case
#
#     def update(self, instance, validated_data):
#         steps_data = validated_data.pop('steps', [])  # 假设前端传递了更新后的步骤信息
#         instance = super().update(instance, validated_data)  # 调用父类的update方法来更新Case实例
#
#         # 更新CaseSteps和Step实例（此处仅为示例，具体实现需根据业务逻辑调整）
#         # 您可能需要先删除所有现有的CaseSteps实例，然后根据新的steps_data重新创建它们
#         instance.casesteps_set.all().delete()  # 删除所有现有的CaseSteps实例
#         for step_data in steps_data:
#             step_instance, _ = Step.objects.get_or_create(**step_data)  # 更新或创建Step实例
#             CaseSteps.objects.create(case=instance, step=step_instance, step_index=step_data.get('step_index', 0))
#
#         return instance


class StepSerializer(BaseSerializer):
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)

    class Meta:
        model = Step
        fields = '__all__'


class CaseSerializer(BaseSerializer):
    name = serializers.CharField(allow_blank=False, error_messages={'blank': "用例名称不能为空"})
    # tag = serializers.CharField(many=True, read_only=True, source='tag')
    type = serializers.IntegerField(error_messages={'invalid': '用例类型不能为空'})
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)
    type_name = serializers.CharField(source='get_type_display', read_only=True)
    tag_name = TagNameSerializer(many=True, read_only=True, source='tag')
    step = serializers.ListSerializer(child=StepSerializer())

    class Meta:
        model = Case
        fields = '__all__'

    def get_step(self, obj):
        # 自定义方法来获取并序列化steps字段，保持与create方法中的处理逻辑一致
        step = obj.casesteps_set.all()
        return StepSerializer(step, many=True).data

    def create(self, validated_data):
        validated_data['create_by'] = self.context['user']
        validated_data['update_by'] = self.context['user']
        steps_data = validated_data.pop('step')
        tags_data = validated_data.pop('tag')
        case = Case.objects.create(**validated_data)
        case.tag.set(tags_data)
        for index, step_data in enumerate(steps_data):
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
            print(step_data, 'data')
            step_instance = Step.objects.get(step_data['id'])
            step_instance.update(**step_data)
            case_step_instance = CaseSteps.objects.filter(case=instance, step=step_instance)
            case_step_instance.update(step_index=index)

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
