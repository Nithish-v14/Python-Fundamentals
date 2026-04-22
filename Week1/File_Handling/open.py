file = open("data.txt", "r")
if(file):
    print("File opened successfully")
else:
    print("Error opening file")
file.close()
