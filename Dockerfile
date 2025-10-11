# 基础镜像 python:3.9-alpine
FROM dev-harbor.tuns.com.cn/base/python-testplatform:3.9-alpine

# 创建app目录并切换进入目录下
WORKDIR /app

COPY . .

RUN sed -i 's/dl-cdn.alpinelinux.org/mirrors.ustc.edu.cn/g' /etc/apk/repositories && \
    apk update && \
    apk upgrade && \
    apk add --no-cache tzdata mariadb-dev gcc g++ libc-dev musl-dev linux-headers libffi-dev openssl-dev&& \
    python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple --upgrade pip && \
    pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple/ -r requirements.txt && \
    chmod 777 ./entrypoint.sh

# 创建日志挂载点
VOLUME /app/logs/

EXPOSE 8000

# 容器启动时执行shell脚本
ENTRYPOINT ["./entrypoint.sh"]

