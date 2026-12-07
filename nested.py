# nested function 

def outer():
    msg = "Hi from outer"
    def inner():
        print(msg)
    inner()
outer()