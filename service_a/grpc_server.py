import grpc
from concurrent import futures
import time

import user_pb2
import user_pb2_grpc

# mock database
USERS = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com", "is_active": True},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com", "is_active": False},
}

CATS = {
    1: {
        "id": 1, 
        "name": "Siamese", 
        "origin": "Thailand", 
        "temperament": "Social, Intelligent, Playful"
    },
    2: {
        "id": 2, 
        "name": "Persian", 
        "origin": "Iran", 
        "temperament": "Quiet, Gentle, Sweet"
    },
}

class UserService(user_pb2_grpc.UserServiceServicer):

    def GetUser(self, request, context):
        user_id = request.user_id

        if user_id not in USERS:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("User not found")
            return user_pb2.UserResponse()

        user = USERS[user_id]
        return user_pb2.UserResponse(
            id=user["id"], 
            name=user["name"],
            email=user["email"],
            is_active=user["is_active"]
        )

    def GetCat(self, request, context):
        cat_id = request.cat_id
        
        if cat_id not in CATS:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Cat not found")
            return user_pb2.CatResponse()

        cat = CATS[cat_id]
        return user_pb2.CatResponse(
            id=cat["id"],
            name=cat["name"],
            origin=cat["origin"],
            temperament=cat["temperament"]
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("User Service (gRPC) running on port 50051")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
