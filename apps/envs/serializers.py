from utils.base import BaseSerializer
from apps.envs.models import (
    Env,
    Service,
    EnvDb,
)


class EnvSerializers(BaseSerializer):

    class Meta:
        model = Env
        fields = '__all__'


class ServiceSerializers(BaseSerializer):

    class Meta:
        model = Service
        fields = '__all__'

