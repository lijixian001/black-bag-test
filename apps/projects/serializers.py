from rest_framework import serializers

from .models import Project
from utils.base import BaseSerializer


class ProjectSerializer(BaseSerializer):

    class Meta:
        model = Project
        fields = '__all__'


