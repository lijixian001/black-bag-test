# BlackBagTest

#### 介绍
BlackBagTest 是一个开源的测试平台，支持零代码实现接口、web ui、app ui 自动化测试，平台主要包括用户管理、项目管理、环境管理、接口管理、公共资源、套件管理、用例管理、报告管理模块。
#### 软件架构
- 后端：Python + Django + RestFramework + Requests + Selenium + Appium + Celery + Mysql + Redis
- 前端：Vue3 + ElementPuls + VueRouter + Axios， 项目地址：https://gitee.com/zengqicheng/black-bag-web


#### 项目Docker部署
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


#### 使用说明
[线上体验地址](http://39.101.141.162:8080/#/user/login) 账号/密码：admin/admin, 下面以该测试平台为例，创建API用例和UI用例去熟悉该平台的用法
1.  【项目管理】中【项目列表】会展示该平台下所有用户创建的项目，只有该项目的创建者才有编辑，删除权限，对于非自己创建的项目，可以在项目列表中申请加入该项目，申请后项目创建者会在【我的项目申请】中收到一个项目申请审核，同意后则会在【我的项目】列表中展示该项目的入口，对于自己申请加入的项目，可在【我申请的项目】中查看自己申请的记录，也可以创建属于自己的项目，点击【进入】按钮后可进入项目首页，会展示该项目下相关的数据
    
2.  创建一个UI用例，以该平台的登录页面做介绍，参考用例：http://39.101.141.162:8080/#/test/caseEdit?id=1
    - 【环境管理】-【环境列表】下添加一个环境名叫【pro】的环境，
    - 【环境管理】-【平台列表】下添加一个叫【测试平台】的平台
    - 【环境管理】-【平台列表】-【平台环境列表】下添加该平台对应的环境下的域名配置
    - 【环境管理】-【模块列表】下创建一个登录模块
    - 【环境管理】-【页面列表】列表下创建一个登录页面，
    - 【元素管理】-【元素列表】下创建登录页面中，用户名输入框，密码输入框，登录按钮的元素定位方式
    - 【用例管理】-【标签列表】下添加用例标签
    - 【用例管理】-【用例列表】下添加用例
    - 【用例管理】-【用例详情】中点击【保存】按钮后，点击【执行】按钮，点击【查看】按钮可查看该用例执行日志

3.  创建一个API用例，以该平台的登录接口做介绍，参考用例：http://39.101.141.162:8080/#/test/caseEdit?id=3
    - 【环境管理】-【服务列表】下添加一个叫【测试平台】的服务
    - 【环境管理】-【环境服务列表】下添加该服务对应的域名
    - 【环境管理】-【请求头列表】下添加一个通用的请求头
    - 【接口管理】-【接口列表】下添加登录接口
    - 【用例管理】-【用例列表】下添加用例

4.  关于多接口执行，参考用例：http://39.101.141.162:8080/#/test/caseEdit?id=4 登录后创建一个项目

5.  关于变量设置规则
    - 变量可以在用例中的全局变量中设置，也可以在接口请求后通过jsonpath表达式去设置，也可以通过一个函数的返回值去设置
    - 变量引用规则就是${变量名}, 函数调用规则f{函数名}，带参数调用规则f{函数名,参数1，参数2，..}，参数不是字符串f{函数名,int(参数1),float(参数2),list(参数3),dict(参数4),bool(0)),其中分别代表将参数转换成对应的数据类型，其中bool(0)代表False，bool(1)代表True，
    - 函数调用可以在两个地方设置，一个是用例全局变量中，一个就是接口的请求体或请求参数中，函数包含系统自带的faker函数以及用户自定义的脚本函数
    - 接口的响应状态码，系统会自动设置为status_code_ + 该用例的第几个步骤去接受，比如只有一个登录接口的测试步骤，获取对应的接口状态码就是${status_code_1}
    
6.  关于用例套件
    - 支持按用例按用例类型去过滤，用例标签去过滤以及用例所属模块去过滤
    - 比如 po标签过滤条件 and API类型的过滤条件，就是执行所有即是p0标签的用例还是满足用例类型是API类型的用例，也就是取交集，OR则相反，取并集
    - 按套件执行时，默认生成的报告的名称就是执行时用例套件的名称，所以想报告有意义点，可以在执行前更改套件名称，
    - 套件执行后，可在报告列表报告查看用例执行进度，每执行一条用例就会更新记录
    - 用例套件可以定时执行，可以创建一个定时任务，选择执行环境和套件名称就可以，定时任务规则 * * * * *，具体设置可以参考jenkins

7. 关于平台数据校验
    - 该测试平台目前前端和后端都没有做数据合理性校验，所以可能会出现不可知错误，后续会慢慢加上后端校验

8. 关于用户管理模块
    - 用户管理模块包含， 用户列表/权限列表/角色列表，通过自定义角色可以控制用户对8个模块的访问权限，以及各个页面是否有增删改查的权限，因为权限较大，暂不放开
    
9. 关于脚本管理模块
    -  可以通过自定义函数来实现对该平台未提供功能的扩展,一个脚本对应一个函数名,并且脚本名和函数名要相等,保存后可在测试步骤中选择对应的脚本名称


