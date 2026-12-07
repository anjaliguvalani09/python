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

