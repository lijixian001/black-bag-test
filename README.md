# BlackBagTest

#### 核心亮点

BlackBagTest 是一款 开源、全栈式 的自动化测试平台，覆盖 接口全生命周期管理 与 端到端测试，旨在通过 创新的可视化体验 和 一体化的测试能力，显著降低自动化测试门槛，提升团队协作效率。

📋 接口全生命周期管理
从 接口文档、调试、Mock 到 接口自动化、依赖管理、版本演进，提供统一协作空间。独创的 树表格接口编辑器 支持 JSON 一键导入/导出，每个单元格均可独立绑定 变量、Faker 动态数据、前置接口返回值，让接口配置更直观、更高效。

📦 全栈测试，一站搞定
原生支持 接口测试、Web自动化、App自动化、性能测试，无需在多套工具间切换，统一管理所有测试资产。

📅 灵活的测试计划编排
支持 静态模式（直接关联用例ID）和 动态模式（按标签、模块、优先级等条件自动组合用例）。测试计划可关联功能用例，并通过其关联的自动化脚本一键执行，实现功能与自动化测试的深度融合，大幅提升回归测试效率。

🔗 接口依赖零代码配置
通过 一键绑定 功能，可直接引用前置接口的返回字段，无需编写 JSONPath 或正则提取脚本，让复杂场景编排像搭积木一样简单。

🤖 关键字驱动 UI 自动化
基于 Selenium/Appium 封装，提供 元素库 + 关键字驱动 模式，手工测试人员也能快速上手，大幅降低 UI 自动化脚本编写与维护成本。

⚡ 灵活的性能测试引擎
深度集成 Locust，通过 Python 库函数直接调用，支持分布式压测、自定义指标和实时监控，让性能测试更贴近开发流程。

🔐 精细化权限管控
支持 按钮级权限 和 项目级隔离，可灵活配置不同角色的操作范围，满足多项目团队的安全协作需求。

🌐 开源免费，数据自主
采用 MIT 协议，支持 私有化部署，所有数据完全由您掌控，无商业产品的功能限制和人头费困扰。


#### [快速开始]
##### (https://gitee.com/zengqicheng/black-bag-test/wikis/pages?sort_id=17217230&doc_id=6511433)


#### 后期规划
##### 1. 接入ai，ai自动生成接口自动化用例，ai自愈元素定位，ai自然语言生成平台关键字驱动UI自动化。
##### 2. 完善APP UI自动化，可通过平台在线操作手机，元素定位，
##### 3. 完善性能压测，增加阶梯压测功能，并提高单机压测并发数


#### 学习交流
QQ群号：1042573503
微信号: 1991150972

#### 软件架构
- 后端：Python + Django + RestFramework + Django-filter
- 前端：Vue3 + ElementPuls + Vxe-table + Axios + Vue-router 前端项目连接：https://gitee.com/zengqicheng/black-bag-web
- 自动化测试工具：Requests + Selenium + Appium + Faker + Jsonpath + PyMySQL + Psycopg2-binary
- 数据库：Mysql
- 中间件：Redis
- 异步框架：Celery

#### 平台介绍


##### 登录页
   ![输入图片说明](images/login.png)

##### 导航页
![输入图片说明](images/guide.png)

##### 项目管理页
![输入图片说明](images/project.png)

##### 项目首页
![输入图片说明](images/index_1.png)
![输入图片说明](images/index_2.png)
![输入图片说明](images/index_3.png)

##### 用户角色控制
![输入图片说明](images/role.png)
    

##### 接口管理
![输入图片说明](images/api_list_mng.png)

##### 接口文档
![输入图片说明](images/api_doc_mng.png)

##### 接口测试
![输入图片说明](images/api_test_mng.png)

##### 接口Mock
   ![输入图片说明](images/api_mock.png)

##### 接口自动化

###### 接口场景自动化步骤编写
![输入图片说明](images/api_scene_test.png)

###### 接口依赖无需参数提取，直接一键绑定
![输入图片说明](images/step_params_bind.png)

###### 接口动态数据生成


###### 接口文档字段格式和类型校验
![输入图片说明](images/api_respone_check.png)

###### 接口断言校验一键绑定变量
![输入图片说明](images/check_info.png)

###### 详细的用例执行日志
![输入图片说明](images/api_test_detail_log.png)

##### 性能测试报告
![输入图片说明](images/locust_1.png)
![输入图片说明](images/locust_2.png)
![输入图片说明](images/locust_3.png)

##### 功能测试报告
![输入图片说明](images/func_report_3.png)
![输入图片说明](images/func_report_4.png)

##### web_UI自动化
![输入图片说明](images/web_ui_test.png)

##### APP_UI自动化
![输入图片说明](images/app_ui_test.png)
    

##### 元素库
   ![输入图片说明](images/loc_db.png)

##### 用例管理
![输入图片说明](images/case_mange.png)

##### 数据驱动测试
![输入图片说明](images/case_data_test.png)

#### [快速开始] (https://gitee.com/zengqicheng/black-bag-test/wikis/pages?sort_id=17217230&doc_id=6511433)


#### 后期规划 release_3.0.0

##### 1. 完善测试流程管理，增加功能测试用例管理和缺陷管理功能，功能用例直接绑定自动化用例
##### 2. 测试套件改为测试计划，关联对应功能用例，根据功能用例关联自动化用例批量执行脚本，回填功能测试用例结果，失败并创建缺陷
##### 3. 完善APP UI自动化，可通过平台在线操作手机，元素定位，
##### 4. 完善性能压测，增加阶梯压测功能，并提高单机压测并发数



#### 学习交流
QQ群号：1042573503
微信号: 17674116157



