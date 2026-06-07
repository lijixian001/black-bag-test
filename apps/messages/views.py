from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.decorators import api_view, action
from django.utils import timezone
from django.http import StreamingHttpResponse
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken
import json
import time

from utils.base import BasePageNumberPagination
from apps.messages.models import Message
from apps.messages.filters import MessageFilter
from apps.messages.serializers import MessageSerializer
from utils.base_view import BaseModelViewSet


class MessageViewSet(BaseModelViewSet):
    serializer_class = MessageSerializer
    queryset = Message.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = MessageFilter

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['post'], url_path='mark-read')
    def mark_read(self, request):
        """标记消息为已读"""
        message_ids = request.data.get('message_ids', [])
        if message_ids:
            Message.objects.filter(
                id__in=message_ids,
                user=request.user
            ).update(is_read=True, read_time=timezone.now())
        return Response({'detail': '标记成功'})

    @action(detail=False, methods=['post'], url_path='mark-all-read')
    def mark_all_read(self, request):
        """标记所有消息为已读"""
        Message.objects.filter(
            user=request.user,
            is_read=False
        ).update(is_read=True, read_time=timezone.now())
        return Response({'detail': '全部已读'})


@api_view(['GET'])
def unread_count(request: Request):
    """获取未读消息数量"""
    print(f"unread_count 请求用户: {request.user}")
    print(f"请求认证状态: {request.user.is_authenticated}")
    print(f"请求参数: {request.query_params}")
    
    if not request.user.is_authenticated:
        print("用户未认证")
        return Response({"code": 200, "msg": "ok", "result": {"count": 0}})
    
    queryset = Message.objects.filter(user=request.user, is_read=False)
    
    # 根据 project_id 过滤
    project_id = request.query_params.get('project_id')
    if project_id:
        queryset = queryset.filter(project_id=project_id)
    
    count = queryset.count()
    print(f"未读消息数量: {count}")
    return Response({"count": count})


def message_sse(request):
    """
    SSE 端点，实时推送消息通知
    URL: /message/sse/?token=xxx&user_id=xxx&project_id=xxx
    """
    from django.db.models import Q
    
    # 从查询参数获取 token 和 user_id
    token = request.GET.get('token')
    user_id = request.GET.get('user_id')
    project_id = request.GET.get('project_id')
    
    print(f"SSE 请求 - token: {token}, user_id: {user_id}, project_id: {project_id}")
    
    # 验证 token
    try:
        access_token = AccessToken(token)
        token_user_id = access_token['user_id']
        
        # 验证 user_id 匹配
        if str(token_user_id) != user_id:
            print("用户 ID 不匹配")
            return Response({'error': '用户认证失败'}, status=401)
        
        User = get_user_model()
        user = User.objects.get(id=user_id)
        print(f"SSE 认证成功，用户: {user.username}")
    except (TokenError, InvalidToken, User.DoesNotExist) as e:
        print(f"SSE 认证失败: {e}")
        return Response({'error': '认证失败'}, status=401)
    
    # 定义事件流生成器
    def event_stream():
        last_check_time = timezone.now()
        while True:
            time.sleep(1)  # 每秒检查一次
            
            # 查询新消息
            new_messages_query = Message.objects.filter(
                user=user,
                create_time__gt=last_check_time
            )
            
            # 根据 project_id 过滤
            if project_id:
                new_messages_query = new_messages_query.filter(project_id=project_id)
            
            new_messages = new_messages_query.order_by('-create_time')[:5]
            
            if new_messages.exists():
                # 更新检查时间
                last_check_time = timezone.now()
                
                # 获取未读消息数量
                unread_query = Message.objects.filter(user=user, is_read=False)
                if project_id:
                    unread_query = unread_query.filter(project_id=project_id)
                unread_count = unread_query.count()
                
                # 准备消息数据
                messages_data = []
                for msg in new_messages:
                    messages_data.append({
                        'id': msg.id,
                        'title': msg.title,
                        'content': msg.content,
                        'message_type': msg.message_type,
                        'project_id': msg.project_id,
                        'related_url': msg.related_url,
                        'is_read': msg.is_read,
                        'create_time': msg.create_time.strftime('%Y-%m-%d %H:%M:%S')
                    })
                
                # 发送事件
                event_data = json.dumps({
                    'unread_count': unread_count,
                    'new_messages': messages_data
                })
                yield f'data: {event_data}\n\n'
    
    # 返回 SSE 响应
    response = StreamingHttpResponse(event_stream(), content_type='text/event-stream')
    response['Cache-Control'] = 'no-cache'
    response['Connection'] = 'keep-alive'
    return response