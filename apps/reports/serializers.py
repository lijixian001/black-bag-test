from utils.base import BaseSerializer
from apps.reports.models import Report

from rest_framework import serializers


class ReportSerializer(BaseSerializer):

    class Meta:
        model = Report
        fields = '__all__'
