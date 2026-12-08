class customManger:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step
        if step == 0:
            raise ValueError("Step cannot be zero.")

    def __iter__(self):
        return self

    def __next__(self):
        if self.step > 0:
            if self.current >= self.stop:
                raise StopIteration
        else:
            if self.current <= self.stop:
                raise StopIteration

        value = self.current
        self.current += self.step
        return value
# positive step
obj = customManger(1, 10, 2)
for num in obj:
    print(num)

# negative step
obj = customManger(1, 10, -2)
for num in obj:
    print(num)

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

def mydecorator(func):
    def wrapper():
        print("Before calling the function")
        func()
        print("After calling the function")
    return wrapper
@mydecorator
def say_hello():
    print("hello")

say_hello()

# Lambda function for addition
add = lambda a, b: a + b
print(f"addition of 5 and 3 is: {add(5, 3)}")
# factorical using recursion

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# sorted() example
numbers = [5, 2, 9, 1, 7]
ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)
print(f"Sorted ascending: {ascending}")
print(f"Sorted descending: {descending}")

# filter() example
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
print(f"Even numbers: {even_numbers}")


