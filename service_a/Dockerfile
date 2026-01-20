FROM python:3.10

# ตั้ง working directory ใน container

WORKDIR /app

# Ensure logs are shown immediately
ENV PYTHONUNBUFFERED=1

# copy requirements ก่อนเพื่อ cache layer
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy source code ทั้งหมด
COPY . .

# run gRPC server
CMD ["python", "grpc_server.py"]
