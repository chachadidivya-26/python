# class student:
#     name="penga"
#     def study(self):
#         print("penga is studying")
# s1=student()
# print(s1.name)
# s1.study() #study is a method
##########

# class student:
#     def details(self):
#         print("had breakfast")
# s1=student()
# s1.details()

# student.details(s1)
###########

# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# s1=student("vinay",20)
# s2=student("divya",22)
# print(s1.name,s2.name)
# print(s1.age,s2.age)

# class bank:
#     def __init__(self,balance):
#         self.balance =balance
    
#     def check_balance(self):
#             print(self.balance)

# account=bank(5000)
# account.check_balance()

# class user:
#     def __init__(self,name):
#         self.name=name
#     def login(self):
#         print(self.name,"logged in")

# u1=user("nibba")
# u1.login()

 

# class father:
#     def house(self):
#        print("father has a house")
# class son(father):
#    def bike(self):
#       print("son has a bike")

# s=son()
# s.house()
# s.bike()

################

# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def eat(self):
#         print(f"{self.name} is eating.")

# class Dog(Animal):
#     def bark(self):
#         print(f"{self.name} says Woof!")

# my_dog = Dog("Buddy")
# my_dog.eat()
# my_dog.bark()
######################

class grandfather:
    class father(grandfather):
        class son(father):
            def car(self):
                print("father has a car")
  
g=grandfather()
s.house()
s.car()









