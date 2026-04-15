import requests
import json
import urllib.parse
from datetime import datetime, timezone, timedelta
import pytz


def format_duration(seconds: float) -> str:
    """格式化持续时间"""
    if seconds < 0:
        return "0秒"
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    parts = []
    if hours > 0:
        parts.append(f"{hours}小时")
    if minutes > 0:
        parts.append(f"{minutes}分钟")
    if secs > 0 or not parts:
        parts.append(f"{secs}秒")
    return "".join(parts)


def send_dingtalk_message(webhook_url: str, report_url: str, project_name: str, env_name: str,
                          case_rate: float, case_all: int, case_pass: int, case_fail: int,
                          report_title: str, start_time: datetime, end_time: datetime):
    try:
        # 时区转换
        beijing_tz = pytz.timezone('Asia/Shanghai')
        if start_time.tzinfo is None:
            start_utc = start_time.replace(tzinfo=timezone.utc)
            end_utc = end_time.replace(tzinfo=timezone.utc)
        else:
            start_utc = start_time.astimezone(timezone.utc)
            end_utc = end_time.astimezone(timezone.utc)
        start_local = start_utc.astimezone(beijing_tz)
        end_local = end_utc.astimezone(beijing_tz)

        duration_seconds = (end_local - start_local).total_seconds()
        duration_str = format_duration(duration_seconds)
        percent = case_rate * 100
        start_str = start_local.strftime("%Y-%m-%d %H:%M:%S")
        end_str = end_local.strftime("%Y-%m-%d %H:%M:%S")

        # 通过率显示
        if percent == 100.0:
            pass_rate_display = "100% 🎉"
        else:
            pass_rate_display = f"{percent:.1f}%"

        # 构建 actionCard 文本内容
        card_text = f"""# 🚀 {report_title}

---

## 📋 基础信息

&nbsp;

-  📦  **所属项目**：{project_name}
-  🌍  **执行环境**：{env_name}
-  🕘  **开始时间**：{start_str}
-  🕔  **结束时间**：{end_str}
-  ⌛  **执行耗时**：{duration_str}

&nbsp;

---

## 📊 执行结果

&nbsp;

-  📋  **总用例数**：{case_all} 个
-  ✅  **成功用例数**：{case_pass} 个
-  ❌  **失败用例数**：{case_fail} 个
-  📈  **通过率**：{pass_rate_display}
"""

        # 关键修复：使用钉钉统一跳转协议，强制在外部浏览器打开
        # 对原始 URL 进行编码
        encoded_url = urllib.parse.quote(report_url, safe='')
        # 构建协议链接
        browser_url = f"dingtalk://dingtalkclient/page/link?url={encoded_url}&pc_slide=false"

        data = {
            "msgtype": "actionCard",
            "actionCard": {
                "title": f"测试报告 - {report_title}",
                "text": card_text,
                "hideAvatar": "0",
                "btnOrientation": "0",
                "singleTitle": "📄 查看详细报告",
                "singleURL": browser_url,   # 使用协议链接
                "pc_slide": False           # 同时保留此参数作为兼容
            }
        }

        headers = {
            'Content-Type': 'application/json',
            'User-Agent': 'BlackBagTest-AutoBot/1.0'
        }

        response = requests.post(
            webhook_url,
            headers=headers,
            data=json.dumps(data),
            verify=False,
            timeout=10
        )

        if response.status_code == 200:
            print("✅ 消息发送成功")
            return True
        else:
            print(f"❌ 发送失败，状态码: {response.status_code}")
            print(f"响应内容: {response.text}")
            return False

    except requests.exceptions.Timeout:
        print("❌ 发送超时")
        return False
    except Exception as e:
        print(f"❌ 发送异常: {str(e)}")
        return False