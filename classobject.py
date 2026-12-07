# #class syntax anatomy of a class:
# class student:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print("Hi",self.name)
# s1=student("anjali")
# s1.show()


# #your first class and object
# class car:
#     def __init__(self,brand,color):
#         self.brand=brand
#         self.color=color
#     def describe(self):
#         print(self.color,self.brand)
# car1=car("toyota","red")
# car2=car("honda","blue")
# car1.describe()
# car2.describe()
# print(car1.brand)


# ## understanding __int__self

# class Counter:
#     def __init__(self):
#         self.value = 0

#     def add(self):
#         self.value += 1

# a = Counter()
# b = Counter()

# a.add()
# a.add()
# b.add()

# print(a.value, b.value)



# class Human:
#     def __init__(self):
#         self.name = "Tarzan"
#         self.age = 25
#         self.job = "Software Developer"

#     def display_info(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Job:", self.job)

# tarzan = Human()
# tarzan.display_info()

# #creating an obejct forsherlock holmes
# print("before change")
# indian = Human(Name="superman", Job="python developer",Age=30)
# indian.display_info()

# #deleting the indian object
 

# #hasattr
# class Human:
#     def __init__(self):
#         self.name = "Tarzan"
#         self.age = 25

# tarzan = Human()

# print(hasattr(tarzan, "name"))
# print(hasattr(tarzan, "job"))

class Car:
    def __init__(self, model, brand, fuel, price, color):
        self.model = model
        self.brand = brand
        self.fuel = fuel
        self.price = price
        self.color = color

    def describe(self):
        print(self.model, self.brand, self.fuel,
              self.price, self.color)

    def discount(self):
        discount_price = self.price * 0.10
        final_price = self.price - discount_price
        print("Final Price:", final_price)


car1 = Car("BMW", "BMW", "Petrol", 800000, "Black")

car1.describe()
car1.discount()



