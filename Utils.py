# def greet(name):
#     print(f"Hello {name}")

# #Real DevOps Example: Function + Module

# def check_server(cpu,memory):
#     if cpu < 75 and memory < 80:
#         return "All system normal"
#     else:
#         return "High server load"
    
#monitor_server function
def monitor_server(cpu,memory):
    if cpu < 90 and memory < 85:
        return "All system normal"
    else:
        return "High load"
    

#model_status function

def model_status(name, accuracy):
    if accuracy > 95:
        return f"Model {name} is Excellent"
    elif accuracy > 80:
        return f"Model {name} is Good"
    else: 
        return f"Model {name} is Need Improvemet"