x = "global"
def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)
outer()
print(x)
print(len("python"))

# unbound local error fixing
n = 1
def f():
   global n
   n += 1
f()
#NameError
y=0
def f():
    y = 5
f()
print(y)

# syntaxError(nonlocal)
def outer():
    z=0
    def inner():
        nonlocal z
        print(z)
    inner()
outer()

# sntaxError(global)
a = 10
def f():
    global a
    print(a)
f()


a = 5
def f():
    a = 10
    print(a)
f()
print(a)

total = 0
def add(n):
    global total
    total+=n

add(5)
print(total)

def outer():
    n=1
    def inner():
        nonlocal n
        n=n*3
    inner()
    inner()
    return n
print(outer())

#class syntax anatomy of a class:
class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("Hi",self.name)
s1=student("anjali")
s1.show()


#your first class and object
class car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    def describe(self):
        print(self.color,self.brand)
car1=car("toyota","red")
car2=car("honda","blue")
car1.describe()
car2.describe()
print(car1.brand)


## understanding __int__self

class Counter:
    def __init__(self):
        self.value = 0

    def add(self):
        self.value += 1

a = Counter()
b = Counter()

a.add()
a.add()
b.add()

print(a.value, b.value)
    
    

