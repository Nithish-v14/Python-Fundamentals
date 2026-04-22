numbers = {1, 2, 3, 4}

print(numbers)
print(type(numbers))
print(" ")

#Remove Duplicates Automatically
numbers={1,1,2,2,3,4,5,6}
print(numbers)
print(" ")

#Methods of Set
#1.Add
numbers={1,2,3}
numbers.add(4)
print("After Add : ",numbers)
print(" ")

#2.Remove
numbers={1,2,3,4}
numbers.remove(2)
print("After Remove : ",numbers)
print(" ")

#3.Pop  
numbers={1,2,3,4}
numbers.pop()
print("After Pop : ",numbers)
print(" ")

#4.update
numbers = {1, 2}
numbers.update({3, 4, 5})

print(numbers)
print(" ")

#Set Operations
a = {1, 2, 3}
b = {3, 4, 5}
#1.Union
union_set = a.union(b)
print("Union:", union_set)
print("")

#2.Intersection - Common elements in both sets
intersection_set = a.intersection(b)
print("Intersection:", intersection_set)
print(" ")

#3.Difference
difference_set = a.difference(b)
print("Difference:", difference_set)
print(" ")

#4.Symmetric Difference - Non Common elements in both sets
symmetric_difference_set = a.symmetric_difference(b)
print("Symmetric Difference:", symmetric_difference_set)
