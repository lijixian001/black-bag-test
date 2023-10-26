from utils.base import BaseSerializer
from apps.envs.models import (
    Env,
    EnvDb,
)


class EnvSerializers(BaseSerializer):

    class Meta:
        model = Env
        fields = '__all__'

