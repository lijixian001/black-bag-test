from django.db import models


class BaseModel(models.Model):
    is_delete = models.BooleanField('逻辑删除', help_text='逻辑删除', default=False)

    class Meta:
        abstract = True
