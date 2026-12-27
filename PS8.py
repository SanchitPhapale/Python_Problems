# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter a third number: "))
# def greatest(a, b, c):
#   if a > b and a > c:
#     print(a, "is the greatest number.")
#   elif b > a and b > c:
#     print(b, "is the greatest number.")
#   else:
#     print(c, "is the greatest number.")
# greatest(a, b, c)



# celsius = float(input("Enter temperature in Celsius: "))
# def cel(celsius):
#   fah = (celsius * 9/5) + 32
#   print(celsius, "Celsius is equal to", fah, "Fahrenheit.")
# cel(celsius)



# print("a")
# print("b")
# print("c", end="")
# print("d", end="")



# def sum(n):
#   if n == 0:
#         return 0
#   else:
#         return n + sum(n - 1)
# print("Sum of first 10 natural numbers is:", sum(10))  



# def pattern(n):
#   if (n==0):
#     return
#   print("*" * n)
#   pattern(n - 1)
# pattern(5)

# def pattern(n):
#   if (n==0):
#     return
#   pattern(n - 1)
#   print("*" * n)
# no = int(input("Enter a number: ")) 
# pattern(no)



# def fun(inch):
#   cm = inch * 2.54
#   print(inch, "inch is equal to", cm, "cm.")
# fun(10)  



# def rem(l, word):
#   n = []
#   for item in l:
#     if not(item == word):
#       n.append(item.strip(word))
#   return n
# l = ["apple", "banana", "cherry", "banana", "date", "na"]
# print(rem(l, "na"))



# def table(n):
#   for i in range(1, 11):
#         print(n, "x", i, "=", n*i)
# table(12)        