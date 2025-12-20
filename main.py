import gevent.monkey
gevent.monkey.patch_all()
import sys
import requests
import time
from PyQt5.QtCore import QUrl
from PyQt5.QtGui import QDesktopServices
from core.locust.locust_model import (
    start_standalone_locust_headless_programmatically,
    start_standalone_locust_web_ui_programmatically,
    start_master_locust_web_ui_programmatically,
    start_work_locust_programmatically,
    start_master_locust_headless_programmatically
)
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QFormLayout, QLineEdit, QComboBox, QSpinBox, \
    QPushButton, QLabel


class TestConfigApp(QWidget):
    def __init__(self):
        super().__init__()

        # 初始化UI
        self.initUI()
        self.web_ui = False

    def initUI(self):
        # 设置窗口
        self.setWindowTitle('locust')
        self.setFixedSize(450, 350)
        self.setGeometry(100, 100, 400, 300)
        self.max_num = 1000000000

        # 创建布局
        layout = QVBoxLayout()

        # 创建表单布局
        self.form_layout = QFormLayout()

        # 测试平台后端域名
        self.backend_domain_input = QLineEdit(self)
        self.backend_domain_input.setText('http://127.0.0.1:8000')
        self.form_layout.addRow('测试平台后端域名:', self.backend_domain_input)

        # 分布式模式
        self.work_mode_combobox = QComboBox(self)
        self.work_mode_combobox.addItems(['Standalone', 'Master', 'Work'])
        self.work_mode_combobox.currentIndexChanged.connect(self.toggleFields)
        self.form_layout.addRow('分布式模式:', self.work_mode_combobox)

        # 运行模式
        self.run_mode_combobox = QComboBox(self)
        self.run_mode_combobox.addItems(['Headless']) # WebUI
        self.run_mode_combobox.currentIndexChanged.connect(self.toggleFields)
        self.form_layout.addRow('运行模式:', self.run_mode_combobox)

        # 用户ID
        self.user_id_input = QSpinBox(self)
        self.user_id_input.setRange(1, self.max_num)
        self.form_layout.addRow('用户ID:', self.user_id_input)

        # 环境ID
        self.env_id_input = QSpinBox(self)
        self.env_id_input.setRange(1, self.max_num)
        self.form_layout.addRow('环境ID:', self.env_id_input)

        # 用例ID
        self.case_id_input = QSpinBox(self)
        self.case_id_input.setRange(1, self.max_num)
        self.form_layout.addRow('用例ID:', self.case_id_input)

        # master 节点 IP
        self.master_ip_input = QLineEdit(self)
        self.master_ip_input.setText('127.0.0.1')
        self.form_layout.addRow('Master节点IP:', self.master_ip_input)

        # work 节点工数量
        self.work_count_input = QSpinBox(self)
        self.work_count_input.setRange(1, self.max_num)
        self.work_count_input.setValue(1)
        self.form_layout.addRow('期望Work节点数量:', self.work_count_input)

        # Web UI 端口
        # self.web_port_input = QSpinBox(self)
        # self.web_port_input.setRange(1, self.max_num)
        # self.web_port_input.setValue(8089)
        # self.form_layout.addRow('前端访问端口:', self.web_port_input)

        # 压测域名
        self.test_domain_input = QLineEdit(self)
        self.test_domain_input.setText("http://127.0.0.1:8000")
        self.form_layout.addRow('压测域名:', self.test_domain_input)

        # 并发用户数
        self.concurrent_users_input = QSpinBox(self)
        self.concurrent_users_input.setRange(1, self.max_num)
        self.form_layout.addRow('并发用户数:', self.concurrent_users_input)

        # 每秒启动用户数
        self.users_per_second_input = QSpinBox(self)
        self.users_per_second_input.setRange(1, self.max_num)
        self.form_layout.addRow('每秒启动用户数:', self.users_per_second_input)

        # 运行时间
        self.run_time_input = QSpinBox(self)
        self.run_time_input.setRange(1, self.max_num)
        self.form_layout.addRow('运行时间 (秒):', self.run_time_input)

        # 添加表单布局到主布局
        layout.addLayout(self.form_layout)

        # 提交按钮
        self.submit_button = QPushButton('开始执行压测', self)
        self.submit_button.clicked.connect(self.submitForm)
        layout.addWidget(self.submit_button)

        # 设置主窗口布局
        self.setLayout(layout)

        # 初始化显示模式
        self.toggleFields()

    @staticmethod
    def get_report_id(server_host, case_id, user_id, env_id, max_user, rate, duration, cpu=0, memory=0):
        start_time = time.strftime('%Y-%m-%dT%H:%M:%S')
        report_data = {
            'case': case_id,
            'user': user_id,
            'env': env_id,
            'max_user': max_user,
            'rate': rate,
            'cpu': cpu,
            'memory': memory,
            'duration': duration,
            'start_time': start_time,
            'end_time': start_time
        }
        response = requests.post(url=server_host + f'/report/locust/', json=report_data).json()
        print(response, 'data')
        return response['result']['id']

    def toggleFields(self):
        """根据选择的运行模式隐藏或显示相关字段"""
        run_mode = self.run_mode_combobox.currentText()
        work_mode = self.work_mode_combobox.currentText()

        if work_mode == 'Standalone':
            self.master_ip_input.setEnabled(False)
            self.work_count_input.setEnabled(False)
            if run_mode == 'WebUI':
                self.test_domain_input.setEnabled(False)
                # self.web_port_input.setEnabled(True)
                self.concurrent_users_input.setEnabled(False)
                self.users_per_second_input.setEnabled(False)
                self.run_time_input.setEnabled(False)
                self.submit_button.setText("启动Web服务")
            else:
                self.backend_domain_input.setEnabled(True)
                # self.web_port_input.setEnabled(False)
                self.test_domain_input.setEnabled(True)
                self.concurrent_users_input.setEnabled(True)
                self.users_per_second_input.setEnabled(True)
                self.run_time_input.setEnabled(True)
                self.submit_button.setText("开始执行压测")
        elif work_mode == 'Master':
            self.master_ip_input.setEnabled(False)
            if run_mode == 'WebUI':
                self.test_domain_input.setEnabled(False)
                self.work_count_input.setEnabled(False)
                # self.web_port_input.setEnabled(True)
                self.concurrent_users_input.setEnabled(False)
                self.users_per_second_input.setEnabled(False)
                self.run_time_input.setEnabled(False)
                self.submit_button.setText("启动Web服务")
            else:
                self.work_count_input.setEnabled(True)
                self.backend_domain_input.setEnabled(True)
                # self.web_port_input.setEnabled(False)
                self.test_domain_input.setEnabled(True)
                self.concurrent_users_input.setEnabled(True)
                self.users_per_second_input.setEnabled(True)
                self.run_time_input.setEnabled(True)
                self.submit_button.setText("开始执行压测")
        else:
            self.master_ip_input.setEnabled(True)
            self.work_count_input.setEnabled(False)
            if run_mode == 'WebUI':
                self.test_domain_input.setEnabled(False)
                # self.web_port_input.setEnabled(False)
                self.concurrent_users_input.setEnabled(False)
                self.users_per_second_input.setEnabled(False)
                self.run_time_input.setEnabled(False)
                self.submit_button.setText("加入Master节点")

    # def closeEvent(self, event):
    #     self.web_ui.stop()
    #
    #     event.accept()

    def submitForm(self):

        # 获取输入的值
        backend_domain = self.backend_domain_input.text()
        # web_port = self.web_port_input.value()
        web_port = 8089
        test_domain = self.test_domain_input.text()
        run_mode = self.run_mode_combobox.currentText()
        work_mode = self.work_mode_combobox.currentText()
        concurrent_users = self.concurrent_users_input.value()
        users_per_second = self.users_per_second_input.value()
        run_time = self.run_time_input.value()
        case_id = self.case_id_input.value()
        env_id = self.env_id_input.value()
        user_id = self.user_id_input.value()
        master_ip = self.master_ip_input.text()
        work_count = self.work_count_input.value()

        if work_mode == 'Standalone':
            report_id = self.get_report_id(backend_domain, case_id, user_id, env_id, concurrent_users,
                                           users_per_second, run_time)
            if run_mode == 'WebUI':
                url = QUrl(f"http://127.0.0.1:{web_port}")  # 替换为你的网址
                QDesktopServices.openUrl(url)
                start_standalone_locust_web_ui_programmatically(work_mode, case_id, env_id, user_id, backend_domain,
                                                                web_port, report_id)

            else:
                start_standalone_locust_headless_programmatically(work_mode, case_id, env_id, user_id, backend_domain,
                                                                  run_time, users_per_second, concurrent_users,
                                                                  test_domain, report_id)
        elif work_mode == 'Master':
            report_id = self.get_report_id(backend_domain, case_id, user_id, env_id, concurrent_users,
                                           users_per_second, run_time)
            if run_mode == 'WebUI':
                url = QUrl(f"http://127.0.0.1:{web_port}")  # 替换为你的网址
                QDesktopServices.openUrl(url)
                start_master_locust_web_ui_programmatically(work_mode, case_id, env_id, user_id, backend_domain,
                                                            web_port)

            else:
                start_master_locust_headless_programmatically(work_mode, case_id, env_id, user_id, backend_domain,
                                                              run_time, users_per_second, concurrent_users, test_domain,
                                                              work_count, report_id)
        else:
            start_work_locust_programmatically(work_mode, case_id, env_id, user_id, backend_domain, master_ip)


if __name__ == '__main__':
    # pyinstaller -F --icon=./core/locust/locust.ico
    # --add-data
    # "C:\Users\18273\AppData\Local\Programs\Python\Python39\Lib\site-packages\locust\webui\dist;locust/webui/dist"
    # main.py
    app = QApplication(sys.argv)
    window = TestConfigApp()
    window.show()
    sys.exit(app.exec_())
