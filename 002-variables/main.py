import random

# Global variables
age = 25
username = 'piseth'

print('My name is ', username)
print('My age is ', age)

# Casting number to string
print('Original type of age ', type(age))
ageAsStr = str(age)
print(ageAsStr, " type of ", type(ageAsStr))
print('-----------------------------')

# Camel case
myVariableName = "Hello"
# Pascal case
MyVariableName = "Hello"
# Snake case
my_variable_name = "Hello"

# Many values to multiple variables
a , b, c = "A" , "B", "C"

print(a)
print(b)
print(c)
print('---------------')

# One value to multiple variable
x = y = z = "Testing One Value"
print(x)
print(y)
print(z)
print('------------------')

# Unpack the collection
fruits = ['orange', 'apple']
f1, f2 = fruits
print(f1)
print(f2)

# Scope variables
def testScopeVar():
    var1 = 100
    print(var1)
    
def testGlobalVar():
    global var1
    var1 = 100
    print(var1)
    print("Print age as a global variable value : ", age)

testScopeVar()
var1 = 1000
print(var1)

# Data types
print('-----------------------')
print("Data type in python")

# Str
StrDemo = "Hello Cambo"

# Numberic ( int, float, complex )
NumDemo = 20
NumDemo2 = 20.5
NumDemo3 = 1j

# Sequence ( list, tuple, range )
ListDemo = ['a', 'b', 'c']
TupleDemo = ('x', 'y' , 'z')
RangeDemo = range(60)
print(RangeDemo)

# Mapping
DicionaryDemo = {"name" : "John", "age" : 36}
print(DicionaryDemo)

# Set
SetDemo = {"apple", "banana", "cherry"}
print(SetDemo)
FrozenSetDemo = frozenset({"apple", "banana", "cherry"})
print(FrozenSetDemo)

# Boolean
isSingle = True
isMarried = False

# Binary
demoVar1 = b"Hello"
print(demoVar1)
print(bytearray(5))
print(memoryview(bytes(5)))

# None
sth = None
print(sth)

# Random number
print('---------------')
print(random.randrange(0, 10))

# Casting flaot to int
value1 = 12.5
catValue1 = int(value1)
print(catValue1)
