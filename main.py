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
obj = customManger(10, 1, -2)
for num in obj:
    print(num)
            