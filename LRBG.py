x = "global"
def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)
outer()
print(x)
print(len("python"))

# error fixing
n = 1
def f():
   n += 1
f()
