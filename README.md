# BlackBagTest

#### 介绍
BlackBagTest 是一个开源的自动化测试平台，支持接口测试，接口自动化，Web Ui自动化，App Ui自动化，平台采用关键字驱动原理，Requests库驱动接口测试，Selenium驱动Web Ui测试，Appium驱动App Ui测试，且内置faker数据生成，支持自定义函数，以及步骤的逻辑判断，从而能支持复杂的用例场景编写，平台主要包含用户管理，项目管理，环境管理，脚本管理，接口管理，用例管理，套件管理，报告管理模块

#### 核心功能和亮点
- 项目管理
    - 每个项目数据隔离，互不影响。
    - 项目权限需要用户申请经项目创建者审批通过或项目创建者直接添加项目成员才可开放访问入口。
    - 支持项目维度测试执行消息推送邮箱，钉钉，飞书。
- 权限管理
    - 用户前端页面访问权限支持动态配置。
    - 用户权限颗粒度支持到按钮增删改查。
    - 页面菜单图标支持动态配置。
- 环境管理
    - 测试环境支持一键切换。
    - 接口用例支持全局添加Headers绕过接口鉴权。
    - WEB UI用例支持全局添加Cookie/Session/LocalStorage绕过登录。
    - 自定义测试模块并支持树结构展示
- 接口管理
    - 支持接口参数一键导入。
    - 支持不同响应状态码的响应体配置。
- 公共资源
    - 支持自定义项目常用的接口枚举值。
    - 支持UI元素按PO模式统一管理。
    - 系统内置几十种常用faker函数，动态生成手机号，人名等测试数据。
    - 支持自定义python函数生成动态接口参数，以及复杂的逻辑判断。
    - 支持Selenium，Appium所有API操作，以及详细的函数入参，返回参数说明。
- 用例管理：
    - 支持自定义测试标签关联用例。
    - 测试步骤支持添加Requests，Selenium，Appium，SQL，python自定义脚本等混合步骤，比如可以先调用接口去创建前置测试数据，在去调用Selenium去完成对应的页面操作。
    - 测试步骤支持多用例复用，一个用例可以支持多个步骤，一个步骤也可以支持多个用例。
    - 用例变量支持配置全局环境变量，用例变量，以及步骤变量。
    - 步骤是否执行支持多维度配置，比如通过开关配置是否执行，通过IF条件判断是否执行，通过For循环多次执行，通过While直到满足什么条件才退出执行（支持配置最大循环次数），以及步骤断言失败是否继续执行下一步。
    - 多接口依赖不需要用户自己提取参数，可通过页面操作直接一键绑定（ **超级方便且提效** ）。
    - 接口步骤断言支持校验值，校验类型，校验是否必含，同样也不需要用户做参数提取，直接选择对应响应字段是否需要做断言操作就可以（ **超级方便且提效** ）。
    - 接口请求头，请求体，响应体等参数都支持一键导入。
    - 单用例支持异步或同步执行，且可动态配置执行次数。
    - 手工测试数据支持在数据工厂一键构造，可通过API或SQL来构造测试数据。
    - 超详细且美观的测试执行日志，UI测试步骤自动截图并可在执行日志中查看。
- 套件管理
    - 用例套件执行支持测试类型维度配置，比如只执行API类型用例，或UI类型用例，也支持模块维度配置，比如只执行某个模块，还可配置按标签维度去执行测试用例或多个维度组合取交集或并集执行。
    - 支持动态配置用例执行失败用例重试次数，以防UI元素或网络不稳定或系统升级导致的用例执行失败。
    - 支持并发执行，加快用例执行速度，执行速度取决于你配置的执行机数量。
- 测试报告：
    - 按用例标签，用例所属模块，用例类型多维度统计了用例执行成功，失败的情况。
    - 可实时查看测试进度并访问测试执行日志。
- 定时任务
    - 支持配置定时任务去执行测试套件

#### 软件架构
- 后端：Python + Django + RestFramework + Django-filter
- 前端：Vue3 + ElementPuls + Vxe-table + Axios + Vue-router 前端项目连接：https://gitee.com/zengqicheng/black-bag-web
- 自动化测试工具：Requests + Selenium + Appium + Faker + Jsonpath + PyMySQL + Psycopg2-binary
- 数据库：Mysql
- 中间件：Redis
- 异步框架：Celery


#### 项目部署
##### 本地部署
1. 后端部署，克隆后端项目，安装python环境，执行python install -r requirements
2. 迁移数据库和创建第一个用户，参考根目录下的entrypoint.sh文件
3. 需要异步执行和定时任务，需要在本地启动Redis服务，并在setting_dev.py文件中配置 CELERY_BROKER_URL，CELERY_RESULT_BACKEND 的Redis地址 （不需要异步执行忽略该步骤）
4. 启动Celery服务，参考根目录下supervisord.conf文件中最后两个命令。
5. 前端部署，克隆前端项目，安装node.js环境，
6. 在项目根目录下执行npm install
7. 修改后端服务地址，在src/api/index.js中的baseURL中。
8. 启用项目，npm run serve

##### Doker部署
1. 创建桥接网络
- docker network create zqc_net

2. 构建Mysql容器
- docker run --name zqc_db --restart=always -d --network zqc_net -p 3306:3306 -v zqc_db:/var/lib/mysql -e MARIADB_ROOT_PASSWORD=zqc_db -e MARIADB_DATABASE=blackbag mariadb:latest

3. 构建Redis容器
- docker run --name zqc_redis --restart=always -d --network zqc_net -p 6379:6379 -v /root/redis.conf:/usr/local/etc/redis/redis.conf redis:alpine redis-server /usr/local/etc/redis/redis.conf

4. 构建BlackBagTest后端服务容器
- 进入后端项目根目录下执行命令创建后端服务镜像
    - docker build -t blackbag .
- 构建后端服务镜像 
    - docker run --name blackbag --network zqc_net -d -p 8000:8000 -v  logs:/app/logs blackbag

5. 构建Nginx容器
    -  npm run build
    - docker run -d --name zqc_nginx --network zqc_net -p 8080:8080 -p 8088:8000 -v /root/zqc/nginx/default.conf:/etc/nginx/conf.d/default.conf -v /root/zqc/nginx/dist/:/usr/share/nginx/html/dist/ nginx:alpine

#### 后期规划
- 引入性能测试，将支持选择接口用例直接生成性能测试脚本基于locust框架
- 增加其他协议测试，目前只支持http协议
- 添加Mock服务功能

#### 线上体验地址
- [线上体验地址](http://39.101.141.162:8080/#/user/login) 账号/密码：admin_001/admin_001, 服务器资源有限。不支持APP测试和Selenium Grid 并行测试，因为一直在迭代，线上部署的不是最新代码。

#### 快速开始
- [创建接口自动化用例](https://gitee.com/zengqicheng/black-bag-test/wikis/%E6%8E%A5%E5%8F%A3%E8%87%AA%E5%8A%A8%E5%8C%96%E7%94%A8%E4%BE%8B%E7%BC%96%E5%86%99/1.%20%E7%8E%AF%E5%A2%83%E5%87%86%E5%A4%87%E5%B7%A5%E4%BD%9C)

#### 学习交流
QQ群号：1042573503
支援作者：
![输入图片说明](53bc51b113e9f646adabf1a277dd09f.jpg)



