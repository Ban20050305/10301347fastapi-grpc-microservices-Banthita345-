import grpc
import user_pb2
import user_pb2_grpc

channel = grpc.insecure_channel("service_a:50051")
stub = user_pb2_grpc.UserServiceStub(channel)

def get_user(user_id: int):
    request = user_pb2.UserRequest(user_id=user_id)
    return stub.GetUser(request)

def get_cat(cat_id: int):
    request = user_pb2.CatRequest(cat_id=cat_id)
    return stub.GetCat(request)
