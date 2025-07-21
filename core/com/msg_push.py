import requests
import json



def send_dingtalk_message(webhook_url: str, report_url: str, case_rate: float, case_all: int, case_pass: int,
                          case_fail: int, case_skip: int, report_title):
    """
    推送钉钉测试报告
    """
    try:
        # 发送报告内容
        text = f"标题：{report_title}" \
               f"\n用例通过率：{case_rate * 100}%" \
               f"\n执行用例数：{case_all}个" \
               f"\n成功用例数：{case_pass}个" \
               f"\n失败用例数：{case_fail}个" \
               f"\n跳过用例数：{case_skip}个" \
               f"\n测试报告地址：{report_url}"\
               f"\n账号/密码：read_only/read_only"
        data = {"msgtype": "text", "text": {"content": "%s" % text},
                "at": {
                    # 要@的人
                    "atMobiles": "",
                    # 是否@所有人
                    "isAtAll": False
                }}

        headers = {'Content-Type': 'application/json'}
        response = requests.post(webhook_url, headers=headers, data=json.dumps(data))

        if response.status_code == 200:
            print("Message sent successfully.")
            return True
        else:
            print("Failed to send message. Status code:", response.status_code)
            return False
    except Exception as e:
        print(f'失败原因:{str(e)}')
        return False

