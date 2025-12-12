# #functions
# #Fucntions are the backbone of any proffesnal python code.
# #without them, scripts become messy and impossible to maintain
# #Modules let you organize code and reuse logic across script, just like in production environments

# #Function with return value

# def add(a,b):
#     return a + b

# result = add(10,20)
# print(result)


# #Scope: Local & Variables

# x = 100

# def demo():
#     x = 50
#     print("Inside function:", x)

# demo()
# print("Outside function:", x)


# #Default Arguments & Keyword Arguments
# def deploy_server(name="Prode-01", region="us-east-1"):
#     print(f"Deploying {name} in {region}")

# deploy_server()
# deploy_server(name="Prod-02", region="in-west-2")


# #Modules - Organixe Your code
# #python files (.py) are modules
# #you can impoort function from other files.

# from Utils import greet

# greet("Jey")

# #Real Devops Example: Function + Module

# from Utils import check_server

# servers = [
#     {"name":"Prod-01", "cpu":70, "memory":75},
#     {"name":"Prod-02", "cpu":85, "memory":90}
# ]

# for server in servers:
#     status = check_server(server["cpu"], server["memory"])
#     print(f"{server['name']} - {status}")



#DAY 3 TASKS (Hands-On Practice)
#Task 1: DevOps Function

from Utils import monitor_server

servers = [
    {"name":"Prod-01","cpu":92,"memory":87},
    {"name":"Prod-02","cpu":91,"memory":80},
    {"name":"Prod-03","cpu":60,"memory":50}
]


for server in servers:
    status = monitor_server(server["cpu"],server["memory"])
    print(f"Server {server['name']} - {status}")



# Task 2: MLOps Function
from Utils import model_status

models = [
    {"name":"Model 1", "accuracy":96},
    {"name":"Model 2", "accuracy":85},
    {"name":"Model 3", "accuracy":72}
]

for model in models:
    print(model_status(model["name"],model['accuracy']))




