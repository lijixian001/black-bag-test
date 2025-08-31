import time

import requests
import gevent
from datetime import datetime
from locust import HttpUser, task, between, events
from locust.runners import LocalRunner
from locust.clients import HttpSession
from locust.env import Environment
from locust.web import WebUI, get_html_report
from locust.log import setup_logging
from locust.stats import stats_history, stats_printer
from core.locust.run_locust_case import run_locust_case

setup_logging("INFO")


class LocustHttpClientMng:
    def __init__(self, user_id):
        self.user_id = user_id
        self.session_manager = {}
        self.common_headers = {}

    def add_session_manager(self, host, locust_obj):
        locust_obj.host = host
        if host not in self.session_manager:
            self.session_manager[host] = HttpSession(base_url=host, request_event=locust_obj.environment.events.request,
                                                     user=locust_obj)

    def add_common_headers(self, host, headers):
        if host not in self.common_headers:
            self.common_headers[host] = headers

    def close_all(self):
        [session.close() for session in self.session_manager.values()]


steps = {}

env_params = {}

locust_client_mng = None


# @events.init_command_line_parser.add_listener
# def init_parser(parser):
#     parser.add_argument("--case-id", type=int, help="Case ID to run")
#     parser.add_argument("--env-id", type=int, help="Environment ID")
#     parser.add_argument("--user-id", type=int, help="User ID")
#     parser.add_argument("--server-host", type=str, help="Server HOST")


@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    """在整个测试开始时执行，只执行一次"""
    global steps, env_params, locust_client_mng

    case_id = environment.case_id
    env_id = environment.env_id
    user_id = environment.user_id
    server_host = environment.server_host
    request_data = {'case_id': case_id, 'env_id': env_id, 'server_host': server_host, 'user_id': user_id}
    init_data = requests.post(url=server_host + '/test/init_data/', json=request_data).json()['result']
    steps = init_data['steps']
    env_params = init_data['env_params']
    locust_client_mng = LocustHttpClientMng(user_id=user_id)


@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    # 方法一：获取总的聚合统计信息
    total_stats = environment.stats.total
    print("=== 全局性能统计 ===")
    print(f"总请求数: {total_stats.num_requests}")
    print(f"总失败请求数: {total_stats.num_failures}")
    print(f"失败率: {(total_stats.num_failures / total_stats.num_requests * 100) if total_stats.num_requests > 0 else 0:.2f}%")
    print(f"总平均响应时间: {total_stats.avg_response_time:.2f}ms")
    print(f"最小响应时间: {total_stats.min_response_time or 0:.2f}ms")
    print(f"最大响应时间: {total_stats.max_response_time or 0:.2f}ms")
    print(f"中位数响应时间: {total_stats.get_response_time_percentile(0.5):.2f}ms")
    print(f"90%响应时间: {total_stats.get_response_time_percentile(0.9):.2f}ms")
    print(f"95%响应时间: {total_stats.get_response_time_percentile(0.95):.2f}ms")
    print(f"99%响应时间: {total_stats.get_response_time_percentile(0.99):.2f}ms")
    print(f"当前RPS: {total_stats.current_rps:.2f}")
    print(f"总RPS(平均): {total_stats.total_rps:.2f}")  # 如果可用

    # 方法二：获取每个请求的详细统计信息
    print("\n=== 各请求详细统计 ===")
    for name, stats_entry in environment.stats.entries.items():
        print(f"\n请求名称: {name}")
        print(f"  请求次数: {stats_entry.num_requests}")
        print(f"  失败次数: {stats_entry.num_failures}")
        print(f"  失败率: {(stats_entry.num_failures / stats_entry.num_requests * 100) if stats_entry.num_requests > 0 else 0:.2f}%")
        print(f"  平均响应时间: {stats_entry.avg_response_time:.2f}ms")
        print(f"  最小响应时间: {stats_entry.min_response_time or 0:.2f}ms")
        print(f"  最大响应时间: {stats_entry.max_response_time or 0:.2f}ms")
        print(f"  中位数响应时间: {stats_entry.get_response_time_percentile(0.5):.2f}ms")
        print(f"  90%响应时间: {stats_entry.get_response_time_percentile(0.9):.2f}ms")
        print(f"  95%响应时间: {stats_entry.get_response_time_percentile(0.95):.2f}ms")
        print(f"  99%响应时间: {stats_entry.get_response_time_percentile(0.99):.2f}ms")
        print(f"  当前RPS: {stats_entry.current_rps:.2f}")


class UserModel(HttpUser):
    # 设置等待时间（1-3秒之间随机）
    wait_time = between(0, 0)
    host = 'http://127.0.0.1'

    @task
    def run_locust(self):
        run_locust_case(steps, locust_client_mng, env_params, self)


def start_standalone_locust_web_ui_programmatically(case_id, env_id, user_id, server_host, web_port):
    # 1. 创建 Environment 和 Runner
    env = Environment(user_classes=[UserModel], events=events)
    env.case_id = case_id
    env.env_id = env_id
    env.user_id = user_id
    env.server_host = server_host
    runner = env.create_local_runner()

    # 2. 启动 Web UI
    web_ui = env.create_web_ui("127.0.0.1", web_port)

    # 3. 触发初始化事件（如果你注册了事件钩子）
    env.events.init.fire(environment=env, runner=runner, web_ui=web_ui)

    # gevent.spawn(stats_printer(env.stats))
    # start a greenlet that save current stats to history
    gevent.spawn(stats_history, runner)

    print(f"🌐 Locust Web UI 已启动: http://127.0.0.1:{web_port}")
    print(f"📋 测试用例ID: {case_id}")
    print(f"🌍 环境ID: {env_id}")
    print(f"👤 用户ID: {user_id}")
    print(f"🚀 目标服务器: {server_host}")
    print("-" * 50)

    web_ui.greenlet.join()
    return web_ui


def start_standalone_locust_headless_programmatically(case_id, env_id, user_id, server_host, run_times, rate, user_num,
                                                      test_host):
    # 1. 创建 Environment 和 Runner
    env = Environment(user_classes=[UserModel], events=events)
    env.host = test_host
    env.case_id = case_id
    env.env_id = env_id
    env.user_id = user_id
    env.server_host = server_host
    runner = env.create_local_runner()

    # 3. 触发初始化事件（如果你注册了事件钩子）
    env.events.init.fire(environment=env, runner=runner)
    # start a greenlet that periodically outputs the current stats
    gevent.spawn(stats_printer(env.stats))
    # start a greenlet that save current stats to history
    gevent.spawn(stats_history, runner)
    # start the test
    runner.start(user_num, spawn_rate=rate)
    # in 30 seconds stop the runner
    gevent.spawn_later(run_times, runner.quit)

    # wait for the greenlets
    runner.greenlet.join()
    generate_html_report(env)


def generate_html_report(env):
    # 获取当前时间
    now = datetime.now()
    # 格式化为适合文件名的字符串（避免使用Windows/Linux文件系统保留字符）
    time_str = now.strftime("%Y%m%d_%H%M%S")
    report_path = f"locust_report_{time_str}.html"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(get_html_report(env, show_download_link=False))

    print(f"📊 测试报告已生成: {report_path}")


def start_master_locust_web_ui_programmatically(case_id, env_id, user_id, server_host, web_port):
    # 1. 创建 Environment 和 Runner
    env = Environment(user_classes=[UserModel], events=events)
    env.case_id = case_id
    env.env_id = env_id
    env.user_id = user_id
    env.server_host = server_host
    runner = env.create_master_runner()

    # 2. 启动 Web UI
    web_ui = env.create_web_ui("127.0.0.1", web_port)

    # 3. 触发初始化事件（如果你注册了事件钩子）
    env.events.init.fire(environment=env, runner=runner, web_ui=web_ui)
    # gevent.spawn(stats_printer(env.stats))
    # start a greenlet that save current stats to history
    gevent.spawn(stats_history, runner)

    print(f"🌐 Locust Web UI 已启动: http://127.0.0.1:{web_port}")
    print(f"📋 测试用例ID: {case_id}")
    print(f"🌍 环境ID: {env_id}")
    print(f"👤 用户ID: {user_id}")
    print(f"🚀 目标服务器: {server_host}")
    print("-" * 50)

    web_ui.greenlet.join()
    return web_ui


def start_master_locust_headless_programmatically(case_id, env_id, user_id, server_host, run_times, rate, user_num,
                                                  test_host, work_count):
    # 1. 创建 Environment 和 Runner
    env = Environment(user_classes=[UserModel], events=events)
    env.host = test_host
    env.case_id = case_id
    env.env_id = env_id
    env.user_id = user_id
    env.server_host = server_host
    runner = env.create_master_runner()

    # 3. 触发初始化事件（如果你注册了事件钩子）
    env.events.init.fire(environment=env, runner=runner)
    # start a greenlet that periodically outputs the current stats
    gevent.spawn(stats_printer(env.stats))
    # start a greenlet that save current stats to history
    gevent.spawn(stats_history, runner)
    # start the test

    while len(runner.clients.ready) < work_count:
        print(f"🌐 已连接{len(runner.clients.ready)}个work节点, 等待{work_count}个work节点连接后开始执行压测")
        time.sleep(1)
    print(f"🌐 已连接{len(runner.clients.ready)}个work节点,开始执行压测")

    runner.start(user_num, spawn_rate=rate)
    # in 30 seconds stop the runner
    gevent.spawn_later(run_times, runner.quit)

    # wait for the greenlets
    runner.greenlet.join()
    generate_html_report(env)
    runner.server.close(linger=0)


def start_work_locust_programmatically(case_id, env_id, user_id, server_host, master_ip):
    # 1. 创建 Environment 和 Runner
    env = Environment(user_classes=[UserModel], events=events)
    env.case_id = case_id
    env.env_id = env_id
    env.user_id = user_id
    env.server_host = server_host
    runner = env.create_worker_runner(master_host=master_ip, master_port=5557)

    # 3. 触发初始化事件（如果你注册了事件钩子）
    env.events.init.fire(environment=env, runner=runner)
    gevent.spawn(stats_printer(env.stats))
    # start a greenlet that save current stats to history
    gevent.spawn(stats_history, runner)
    runner.greenlet.join()
    runner.quit()

