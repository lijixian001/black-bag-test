from rest_framework import serializers

from .models import Project, ProjectAppeal
from utils.base import BaseSerializer
from apps.users.models import User
from apps.users.serializers import UserNameSerializers


class ProjectSerializer(BaseSerializer):

    url = serializers.CharField(required=False, allow_blank=True)
    user_names = serializers.SerializerMethodField()
    has_appeal = serializers.SerializerMethodField()

    def get_user_names(self, obj):
        return User.objects.all().filter(project=obj, is_delete=False).values('id', 'username')

    def get_has_appeal(self, obj):
        appeals = ProjectAppeal.objects.all().filter(project=obj, is_delete=False,
                                                     user=self.context['request'].user.id)
        if appeals:
            return appeals[0].status
        return True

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

