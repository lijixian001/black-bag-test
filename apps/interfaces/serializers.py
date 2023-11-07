from rest_framework import serializers
from utils.base import BaseSerializer
from apps.interfaces.models import Api


class ApiSerializers(BaseSerializer):

    service_name = serializers.CharField(source='service.name', read_only=True)

    class Meta:
        model = Api
        fields = '__all__'

