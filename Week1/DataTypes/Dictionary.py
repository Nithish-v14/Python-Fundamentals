student = {
    "name": "Nithish",
    "age": 21,
    "course": "B.Tech"
}

print(student)
print(type(student))

#Methods of Dictionary
#1.Accessing Values
print("Name:",student["name"])
print(" ")

#2.Adding a Key-Value Pair
student["college"] = "ABC College"
print("Adding a Key-Value Pair")
print(student)
print(" ")
#3.Removing a Key-Value Pair
del student["age"]
print("After Removing a Key-Value Pair")
print(student)
print("")

#4.Update a Value
student["age"] = 22
print("After Updating a Value")
print(student)
print(" ")

#5.Get all keys
student = {"name": "Nithish", "age": 21}
print(student.keys())
print(" ")
#6.Get all values
print(student.values())
print(" ")
#7.Get all key-value pairs   
print(student.items())

