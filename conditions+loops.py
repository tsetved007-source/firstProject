# #Conditions: if/elif/else

# status = "Running"

# if status == "Running":
#     print("Server is healthy ✅")
# elif status == "Stopped":
#     print("Server is down ⚠️")
# else:
#     print("Unknown server status ❌")



# #MLOps model check

# accuracy = 92.5

# if accuracy > 95:
#     print("Model is excellent ")
# elif accuracy > 85:
#     print("Model is good")
# else:
#     print("Model need improvement")



# #Comparison and Logical Operation
# cpu_usage = 70
# memory_usage = 85

# if cpu_usage > 80 or memory_usage > 90:
#     print("High server load!")
# else:
#     print("Server load normal")


# #Loops
# servers = ["prod-01", "Prod-01", "Prod-03"]

# for server in servers:
#     print(f"Checking status of {server}...")


# #while
# count = 0
# while count < 5:
#     print(f"Iteration {count+1}")
#     count +=1



# #Real devops example with Loops + Conditions
# servers = [
#     {"name":"Prod-01","Status":"Running"},
#     {"name":"Prod-02", "Status":"Stopped"},
#     {"name":"Prod-03", "Status":"Running"}
# ]

# for server in servers:
#     if(server["Status"] == "Running"):
#         print(f"{server['name']} Good")
#     else:
#         print(f"{server['name']} Bad")


# #Real MLOps Example
# models =[
#     {"name":"Model-A", "accuracy":96},
#     {"name":"Model-B", "accuracy":88},
#     {"name":"Model-C", "accuracy":82}
# ]

# for model in models:
#     if model['accuracy'] > 95:
#         print(f"{model['name']} is excellent.")
#     elif model["accuracy"] > 85:
#         print(f"{model['name']} is good")
#     else:
#         print(f"{model['name']} need is improvement")


#Hands on practice
#Task 1: Devops Alert
cpu_usage = 70
memory = 75

if cpu_usage < 75 and memory < 80:
    print("All system normal")
else:
    print("High server load")


#Task 2: MLOps Model Check
models = [
    {"name":"model 1","accuracy":96},
    {"name":"model 2","accuracy":86},
    {"name":"model 3","accuracy":72}
]

for model in models:
    if model['accuracy'] > 95:
        print(f"{model['name']} is excellent")
    elif model["accuracy"] > 85:
        print(f"{model['name']} is good")
    else:
        print(f"{model['name']} needs improvement")

#Task 3: Loop Chellange

for server in range(1,6):
    print(f"Checking status of server-{server}")