FROM python:3.11-slim

# 设置工作目录
WORKDIR /app/news

# 设置环境变量，防止 Python 缓存字节码并确保日志实时输出
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 先复制依赖文件（利用 Docker 层缓存，避免重复安装）
COPY requirements.txt .

# 安装系统依赖（用于某些底层库）和 Python 依赖
RUN apt-get update && apt-get install -y --no-install-recommends gcc \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get purge -y gcc && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*

# 复制项目所有代码
COPY . .

CMD ["adk", "api_server", "--host", "0.0.0.0", "--port", "8000"]