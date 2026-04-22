name = "Nithish vijay"

print(name)
print(type(name))
print(len(name)) 

#Methods of String
print('Upper',name.upper())
print('Lower',name.lower())
print(" ")

#First Letter Capital
text = "welcome to python"
print('Capitalize : ',text.capitalize())
print(" ")

#First Letter Capital of Each Word
text = "welcome to python"
print('Title : ',text.title())
print(" ")

#Remove Leading and Trailing Spaces
text = "   Python   "
print('Strip : ',text.strip())
print(" ")

#Replace a Substring
text = "I like Java"
print("Replace word",text.replace("Java","Python"))
print(" ")

#Find a Position
text = "Python is great"
print('Position of is : ',text.find("is"))
print(" ")

#Starts with and Endswith
text = "Python Programming"
print('Startswith : ',text.startswith("Python"))
print('Endswith : ',text.endswith("ing"))


