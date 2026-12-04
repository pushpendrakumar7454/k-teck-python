# number=int(input("Enter a number-: "))

# if(number>0):
#     print("Positive")
# elif(number<0):
#     print("Negative")
# else:
#     print("Zero")    


# a=20
# b=40
# c=80

# if(a>b and a>c):
#     print(a,"is bigger")
# elif (b>a and b>c):
#     print(b,"is bigger")
# else:
#     print(c,"is bigger")        



number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))
opr = input("Enter operator (+, -, *, /, %, //, **): ")

if opr == "+":
    result = number1 + number2

elif opr == "-":
    result = number1 - number2

elif opr == "*":
    result = number1 * number2

elif opr == "/":
    result = number1 / number2

elif opr == "%":
    result = number1 % number2

elif opr == "//":
    result = number1 // number2

elif opr == "**":
    result = number1 ** number2

else:
    print("Invalid operator")
  

print(result)
                  
# if(number%5==0 and number%11==0):
#     print("Number is devided 5 and 11")
# else:
#     print("Number is Wrong")