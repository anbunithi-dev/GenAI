
a=10
b=20

print("select the options:")
print("1. Add")
print("2. Subtract")
print("3. Multiplication")
print("4. Division")
option = input("Enter option (1 or 2 or 3 or 4): ")

if int(option) == 1:
    print("You selected Addition.")
    result = a + b
    print(f"The sum of a and b is: {result}")
elif int(option) == 2:
    print("You selected Subtract.")
    result = b - a
    print(f"The difference of b and a is: {result}")    
elif int(option) == 3 :
    print("you selected Multiplication")
    result = a *b
    print(f"Multiplication of a={a} and b={b} = {result}")
elif int(option) == 4:
     print("you selected Division")
     result = b / a
     print(f"Division of b={b} by a={a}= {result}")
else:
    print("Invalid option selected.")


print("a=%s and b=%s result=%s" % (10, 20, 10+20))
print(type(a))
