def outer():
    count=0
    def inner():
        nonlocal count
        count+=1
        print("inner:", count)
    inner()
    inner()
    print("outer:", count)
outer()