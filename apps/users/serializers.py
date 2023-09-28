from rest_framework_simplejwt.serializers import TokenObtainPairSerializer, TokenRefreshSerializer


class LoginSerializer(TokenObtainPairSerializer):

    def validate(self, attr):
        data = super().validate(attr)
        data['token_refresh'] = data.pop('refresh')
        data['token_access'] = data.pop('access')
        data['id'] = self.user.id
        data['user_name'] = self.user.username
        data['msg'] = '登录成功'
        return data


class MyTokenRefreshSerializer(TokenRefreshSerializer):

    def validate(self, attr):
        data = super().validate(attr)
        data['token_access'] = data.pop('access')
        return data

