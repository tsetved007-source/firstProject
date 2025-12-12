# import csv

# with open("server.csv","w", newline="") as file:
#     writer =csv.writer(file)
#     writer.writerow(["Server","CPU","Memory"])
#     writer.writerow(["Prod-01", 70, 75])
#     writer.writerow(["Prod-02", 90, 82])


# with open("server.csv","r") as file:
#     reader = csv.reader(file)

#     for row in reader:
#         print(row)


import csv
from Utils import model_status


try:
    models = []
    with open("server.csv","r") as file:
        reader = csv.DictReader(file)
        for row in reader:

            try:
                accuracy = float(row["accuracy"])
            except ValueError:
                accuracy = 0

            models.append({
                "name": row["name"],
                "accuracy":accuracy
            })
    with open("model_report.txt", "w") as report:
        for model in models:
            result = model_status(model["name"], model["accuracy"])
            report.write(result + "\n")
    
    print("Model report saved to model_report.txt")

except FileNotFoundError:
    print("Error: models.csv file not found!")
except csv.Error:
    print("Error: Invalid CSV format!")
except Exception as e:
    print("Unexpected Error:", e)
