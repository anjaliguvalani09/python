college = "arya college" # global
def show():
    print("welcome to", college)
show()
print("outsidie:", college)

#same name different variable
x = 10

def text():
    x = 99
    print("inside:", x) # new global x
text()
print("outside:", x)

# changing a global 

count = 0
def add():
    global count
    count = count + 1

add()
add()
print(count)

# without global
#count = 0
#def add():
#   count = count + 1
#add()

# using global keyword

score = 0
def add_points(p):
    global score
    score += p
    print("Scores:", score)

add_points(10)
add_points(5)
print("final score:", score)

