try:
    with open("servers.txt") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found - please check the path")
finally:
    print("Closing connection...")