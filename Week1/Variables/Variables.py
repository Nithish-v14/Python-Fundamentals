#Variable Names
varname="Hi"
_var_name="Hi"
var_name="Hi"

#  2varname="Hi",  var-name="hi",  var name="hi" are invalid 

#1.Type Casting a variable

#1.Implicit Type Casting
a=5
b=2.5
c=a+b
print("Implicit Type Casting:",c)
print(type(c))
print(" ")
#2.Explicit Type Casting (Type Conversion)
a=int(3.5)
b=float(3)
c=str(3)
print("Explict Type Casting:")
print("a",a)
print("b",b)
print("c",c)
print(" ")
#2.Type of a variable
print("Type of Variable")
print(type(a))
print(type(b))
print(type(c))
print(" ")
#3.Memory Location of variable
print("Memory Location of variable")
print(id(a))
print(id(b))
print(id(c))
print(" ")
#4.Many values to multiple variables
a,b,c=1,2,3

print(a)
print(b)
print(c)
#5.one value to multiple variables
a=b=c=10
print(a)
print(b)
print(c)
