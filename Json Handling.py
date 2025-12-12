import json
import logging

jsonData = [
    {
        "name": "Prod-01",
        "cpu": 92,
        "memory": 85
    },
    {
        "name": "Prod-02",
        "cpu": 60,
        "memory": 50
    }
]

#Create a json file
with open("server.json","w") as f:
    json.dump(jsonData, f, indent=4)

#Logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format ="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    with open("server.json","r") as f:
        servers = json.load(f)

    for server in servers:
        name = server["name"]
        cpu = server["cpu"]
        memory = server["memory"]

        if cpu < 90 and memory < 85:
            status = "All system normal"
            logging.info(f"{name} - {status}")
        else:
            status = "High Load"
            logging.info(f"{name} - {status}")

    print("Logs written to app.log")

except FileNotFoundError:
    print("File not found")
except json.JSONDecodeError:
    print("server.json file not found!")
except Exception as e:
    print("Unexpected error:", e)