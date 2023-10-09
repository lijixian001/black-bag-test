from rest_framework import serializers

from .models import Project


class ProjectSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project
        fields = ['id', 'create_time', 'name', 'leader', 'desc', 'info', 'bugs']