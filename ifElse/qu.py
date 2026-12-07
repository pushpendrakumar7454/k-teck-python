# number=int(input("Enter a number-: "))

# if(number>0):
#     print("Positive")
# elif(number<0):
#     print("Negative")
# else:
#     print("Zero")    


# a=20
# b=20
# c=80

# if(a>b and a>c):
#     print(a,"is bigger")
# elif (b>a and b>c):
#     print(b,"is bigger")
# elif(a==b):
#     print(a,"and",b,"same")
# elif(a==c):
#     print(a,"and",c,"is same")



# age = int(input("Enter your age: "))

# if age >= 18:
#     if age >= 60:
#         print("Senior Citizen and Eligible")
#     else:
#         print("Eligible for Voting")
# else:
#     print("Not Eligible for Voting")
    




# number1 = int(input("Enter first number: "))
# number2 = int(input("Enter second number: "))
# opr = input("Enter operator (+, -, *, /, %, //, **): ")

# if opr == "+":
#     result = number1 + number2

# elif opr == "-":
#     result = number1 - number2

# elif opr == "*":
#     result = number1 * number2

# elif opr == "/":
#     result = number1 / number2

# elif opr == "%":
#     result = number1 % number2

# elif opr == "//":
#     result = number1 // number2

# elif opr == "**":
#     result = number1**2

# else:
#     print("Invalid operator")
  

# print(result)
                  
# if(number%5==0 and number%11==0):
#     print("Number is devided 5 and 11")
# else:
#     print("Number is Wrong")


# year=int(input("ENter a year-: "))



# if(year%400==0):
#     print("Leep year")
# elif(year%100==0):
#     print("Not a leep year")
# elif(year%4==0):
#     print("Leep year")
# else:
#     print("Not a leep year")    

# if(year%400==0 and year%100!=0) or(year%4==0):
#     print("leep year")
# else:
#     print("not")    


# char=str(input("Enter a char-: "))

# vowel='aeiou'

# if(not char.isalpha()):
#     print("please enter valid char....")

# else:
#     for i in vowel:
#       if(char==i):
#         print("vowel")
#         break
#     else:
#         print("consonents")    

# if(not char.isalpha()):
#     print("invalid char")



# elif(chr=="a" or char=="e" or chr=="i" or chr=="o" or char=="u"):
#     print("Vowel")
# else:
#     print("consonents")   
#  


# num=int(input("Enter the number-: "))

# if(num>=100 and num<=999):
#     print("three digit number")
# else:
#     print("Not a three digit number")    


# num = int(input("Enter a number: "))

# if  (num <= -100 and num >= -999):
#     print("Three digit number")
# else:
#     print("Not a three digit number")


# password=input("Enter password-: ")

# if(len(password)>=8):
#     print("Valid password")
# else:
#     print("invalid password")    

# (year%4==0 and year%100!=0) or(year%400==0)


# a=90
# b=60
# c=60

# if(a>b):
#     if(a>c):
#         print("a is greater")
#     else:
#         print("c is greater")
# else:
#     if(b>c):
#         print("b is greater")
#     else:print("c is greater")


# a = 60
# b = 60
# c = 40

# if a == b and b == c:
#     print("All numbers are equal")

# elif a == b and a > c:
#     print("a and b are equal and greatest")

# elif b == c and b > a:
#     print("b and c are equal and greatest")

# elif a == c and a > b:
#     print("a and c are equal and greatest")

# elif a > b and a > c:
#     print("a is greatest")

# elif b > a and b > c:
#     print("b is greatest")

# else:
#     print("c is greatest")



# Nested If-Else means writing an if-else statement inside another if or else statement.


# marks = int(input("Enter your marks: "))

# if marks >= 33:
#     print("Student is Pass")

#     if marks > 80:
#         print("Excellent Performance")
#     else:
#         print("Good Performance")

# else:
#     print("Student is Fail")











# mark=int(input("Enter a mark-: "))

# if(mark>100 or mark<0):
#     print("inavlid marks")

# elif(mark>=90):
#     print("gread A+")
#     print("excellent marks")

# elif(mark>=80):
#     print("grade A")
#     print("good marks")
# elif(mark>=70):
#     print("B grade")
#     print("good performance")
# elif(mark>=60):
#     print("Grade c")
#     print("average performance")
# elif(mark>=45):
#     print("grade d")
#     print("Need imporement")
# elif(mark>=33):
#     print("grade E")
#     print("just pass")            
# else:
#     print("fail") 
#     print("please keep learning and  hard work")   



# age=50

# if(age>=18):
#     print("age is elegible")
#     license=input("doo you have licence(YES/NO)-: ")
#     if(license=="YES"):
#         print("elegible fo driving")
# else:
#     print("Not Eligible for Driving License")        



# num=50

# if(num%5==0):
#     print("number devided by 5")
#     if(num%10==0):
#         print(("num also devide by 10"))
#     else:
#         print("num is not devided by 10")    
# else:
#     print("nummber is not devided by five")



# age = int(input("Enter your age: "))

# if age >= 18:
#     print("Age is eligible")

#     ticket = input("Do you have a ticket? (yes/no): ")

#     if ticket == "yes":
#         print("You can enter the movie")
#     else:
#         print("You cannot enter without a ticket")

# else:
#     print("You are not eligible to watch this movie")


# mark=int(input("Enter your marks-: "))

# if(mark>75):
#     print("marks is elegible for schholship")
#     income=int(input("Enter a income-: "))
#     if(income<120000):
#         print("elegible for schholship ")
#     else:
#         print(("income is high so not elegible for schoolship"))
# else:
#     print("mark is low")            


# year=2022


# if(year%4==0):
#     if(year%100==0):
#         if(year%400==0):
#             print("leep year")
#         else:
#             print('not ')
#     else:
#         print("leep")
# else:
#     print("not")                    




# num = int(input("Enter a number: "))

# if num > 100:
#     print("Number is greater than 100")

#     if num % 2 == 0:
#         print("Number is divisible by 2")
#     else:
#         print("Number is not divisible by 2")

# else:
#     print("Number is not greater than 100")


# age=26


# if(age>=22):
#     print("person age is 21 above")
#     income=int(input("Enter a income--: "))

#     if(income>=1200):
#         print("person is elegible for loan")
#     else:
#         print("person is not elegible for loan")
# else:
#     print("person age is leass 21")     
# 


# password=input("Enter a password-:")

# if(len(password)>=8):
#     print("password is low")
#     confim=input("please confirm your password-: ")

#     if(password==confim):
#         print("valid password")
#     else:
#         print("invalid pasword")
# else:
#     print("Password must be at least 8 characters")     
# 
# 
# 
# marks = 75
# entrance_marks = 65

# if marks > 60:
#     if entrance_marks > 50:
#         print("Eligible for college admission")
#     else:
#         print("Not eligible: Entrance marks are low")
# else:
#     print("Not eligible: Marks are low")       