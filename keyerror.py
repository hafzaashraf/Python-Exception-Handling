
try:
    student = {
        "name": "Ali",
        "age": 20,
        "city": "Lahore"
    }

    print(student["marks"])

except KeyError:
    print("Error: This key does not exist.")
