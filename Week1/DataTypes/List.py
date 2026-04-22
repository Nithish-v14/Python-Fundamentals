fruits = ["apple", "banana", "mango"]

print(fruits)
print(type(fruits))

#Methods of List
#1.Append
fruits.append("orange")
print("After Append : ",fruits)
print("")

#2.Insert
fruits.insert(2,"grapes")
print("After Insert : ",fruits)
print(" ")

#3.Remove
fruits.remove("banana")
print("After Remove : ",fruits)
print(" ")

#4.Pop
fruits.pop(1)
print("After Pop : ",fruits)
print(" ")

#5.Extend
num1=[1,2,3]
num2=[4,5,6]
num1.extend(num2)
print("After Extend : ",num1)
print(" ")

#6.Sort
num=[5,7,3,4,2,1,6]
print("Before Sort : ",num)
num.sort()
print("After Sort : ",num)
print("")

#7.Reverse
letters=['a','b','c','d','e']
print("Before Reverse : ",letters)
letters.reverse()
print("After Reverse : ",letters)
