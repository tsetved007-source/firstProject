#Writing to a File

with open("server_status.txt","w") as file:
    file.write("Server Prod-01: Running\n")
    file.write("Server Prod-02: High Load\n")

with open("server_status.txt", "r") as file:
    content = file.read()
    print(content)

with open("server_status.txt","a") as file:
    file.write("Server Prod-03: Down\n")