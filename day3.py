# student=("ram","sam","bheem")
# print(student[-2])
# #tuple is a collection used to store multiple values in a single variable
# numbers=(10,20,30,40)
# print(numbers [-3])

# data=(1,2,3)
# data[0]=100
# print(data)

# x=(1,2,3,2,1,1,1)
# print(x.count(1))
# print(x.count(2))

# x=("apple","banana","grapes","banana")
# print(x.count("banana"))

# num=(10,20,30,40,50)
# print(num[1:4])

# x={1,2,3,2,1,1,1}
# print(x)
# data={1,2,3}
# data.add(4)
# print(data)

# a={1,2,3}
# b={3,4,5}
# print(a|b)

# a={1,2,3}
# b={3,4,5}
# print(a & b)

# def greeting():
#     print("hello students")
#     greeting()

# def add():
#     return 10+20
# result=add()
# print(result)

# def sub():
#     return 10-20
# result=sub()
# print(result)

# def  add (a,b):
#     print(a+b)
#     add(10,20)

# def add(*numbers):
#     print(numbers)
# add(10,20,30,40,50,60)

# def add(*num):
#     total=0
#     for i in num:
#         total +=i
#     print(total)
# add(10,20,30,40,50,60)

# def student(**details):
#     print(details)
#################
#     student(
#         name="divya",
#         age=22,
#         job="sales",
#     )
#     print(student)
#############################
# def student (**details):
#     print("name:" , details["name"])
#     print("age:" , details["age"])
#     print("job:" , details["job"])
# student(
#         name="divya", 
#         age="22",
#         job="sales"
#     )
    
# def square(x):
#     return x*x
# print(square(16))

# square=lambda x:x*x*x
# print(square(25))

# add=lambda a,b:a+b
# print( add(10,20))

# odd_even=lambda n: "even" if n% 2 ==0 else "odd"
# print(odd_even(4))

# upper = lambda s:s.upper()
# print(upper("divya"))

# dinga=lambda text:len(text)
# print(dinga("divya"))

# file=open("student.txt","w")
# file.write("hello")
# file.close()

# print("data written successfully")

# file=open("student.txt","r")
# data=file.read()
# print(data)
# file.close

# file=open("student.txt" , "a")
# file.write("\nhello student")
# file.close()

# print("data appended successfully")

# file=open("student.txt","r")
# print(file.read())
# file.close()

# try:
#     a=10
#     b=25
#     print(a/b)
# except:
#     print("something went wrong")

# try:
#     num=int(input("enter number:"))
#     print(num)
# except ValueError:
#     print("only number allowed")

# try:
#     a=int(input("enter A:"))
#     b=int(input("enter B:"))
#     print(a/b)
# except ZeroDivisionError:
#     print("cannot divide by zero")
# except ValueError:
#     print("enter only numbers")

# try:
#     file =open("data.txt")
#     print(file.read())
# except:
#     print("file error")

# finally:
#     print("program completed")

# try:
#     print(10/2)
# except:
#     print("error")
# else:
#     print("success")









 