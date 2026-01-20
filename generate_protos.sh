#!/bin/bash
# Generate proto files directly into the service directories
# This matches the 'import user_pb2' (flat import) used in the code

echo "Generating proto files for Service A..."
python3 -m grpc_tools.protoc -Iservice_a/proto --python_out=service_a --grpc_python_out=service_a user.proto

echo "Generating proto files for Service B..."
python3 -m grpc_tools.protoc -Iservice_b/proto --python_out=service_b --grpc_python_out=service_b user.proto

echo "Done."
