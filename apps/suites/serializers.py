from utils.base import BaseSerializer
from apps.suites.models import Suite

from rest_framework import serializers


class SuiteSerializer(BaseSerializer):

    class Meta:
        model = Suite
        fields = '__all__'
