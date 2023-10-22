from rest_framework.viewsets import ModelViewSet


class BaseModelViewSet(ModelViewSet):

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(is_delete=False)

    def perform_destroy(self, instance):
        instance.is_delete = True
        instance.save()