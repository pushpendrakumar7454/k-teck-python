# i = 0

# while(i < 5):
#     print(i)
#     i = i + 1


# num=int(input("Enter your num-: "))
# i=1
# while(i<=10):
#     print(num,"X",i, "=" , num*i)
#     i=i+1


# num=int(input("Enter your num-: "))
# i=1
# while(i<=num):
#     print(i)
#     i=i+1

# sum=0
# i=0

# while(i<=100):
#     sum=sum+i
#     i=i+1
# print(sum)        

# i=1

# while(i<=10):
#     print(i*i)
#     i=i+1

# num=int(input("Enter a digit-:"))
# count=0

# while(num>0):
#     num=num//10
#     count=count+1
# print(count)    


# i=0
# while(i<=10):
#     i=i+1
#     if(i==5):
#         continue
#     print(i)


# for i in range(1,11):
#     if(i==6):
#         continue
#     print(i)

# i=0
# count=0

# while(i<=100):
#     if(i%5==0):
#         print(i)
#         count=count+1
#     i=i+1    
# print(count)    


# i = 0

# while i <= 10:
#     if i == 6 or i == 8:
#         i = i + 1
#         continue

#     print(i)
#     i = i + 1



# num=int(input("Enter your num-: "))

# last=num%10

# while(num>=10):
#     num=num//10
# print("Last",last)
# print("First",num)    


# num=int(input("Enter a nuum-: "))

# isPrime=True

# if(num<2):
#     print("Not prime")
# for i in range(2,num):
#     if(num%i==0):
#         isPrime=False
#         break
# if(isPrime):
#     print("Is Prime")
# else:
#     print("Not prime")        




# for num in range(2,101):
#     isPrime=True

#     for i in range(2,num):
#         if(num%i==0):
#             isPrime=False
#             break

#     if(isPrime):
#         print(num)


# num=int(input("Enter your num-:  "))

# largest=0

# while(num>0):
#     digit=num%10

#     if(digit>largest):
#         largest=digit
#     num=num//10
# print(largest)        
    
# num=int(input("Enter a number-:"))

# even=0
# odd=0

# while(num>0):
#     digit=num%10
#     if(digit%2==0):
#         even=even+1
#     else:
#         odd=odd+1
#     num=num//10

# print("Even num :",even)
# print("Odd num :",odd)




# digit ke factorial ka sum
# num=int(input("Enter a number-: "))

# temp=num
# strong=0

# while(num>0):
#     digit=num%10

#     fact=1
#     for i in range(1,digit+1):
#         fact=fact*i
#     strong=strong+fact
#     num=num//10

# if(temp==strong):
#     print("strong number")
# else:
#     print("not")    


# digit ki power ka sum




# num=int(input("Enter a number-: "))
# temp=num
# org=num
# arm=0

# count=0
# while (num>0):
#     num=num//10
#     count=count+1


# while(org>0):
#     digit=org%10
#     arm=arm+digit**count
#     org=org//10


# if(temp==arm):
#     print("Armstrong number")
# else:
#     print("Not")    

# hcf greatest common divisor
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# i = 1
# hcf = 0

# while i <= num1 and i <= num2:

#     if num1 % i == 0 and num2 % i == 0:
#         hcf = i

#     i = i + 1

# print("HCF:", hcf)


# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# hcf = 0

# for i in range(1, min(num1, num2) + 1):

#     if num1 % i == 0 and num2 % i == 0:
#         hcf = i

# print("HCF:", hcf)


# lost common divisor lcm

# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# i = 1

# while True:

#     if i % num1 == 0 and i % num2 == 0:
#         lcm = i
#         break

#     i = i + 1

# print("LCM:", lcm)


# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# for i in range(1, (num1 * num2) + 1):

#     if i % num1 == 0 and i % num2 == 0:
#         lcm = i
#         break

# print("LCM:", lcm)



# num1=int(input("Enter a F number-: "))

# num2=int(input("Enter a S number-: "))

# lcm=0

# for i in range(1,(num1*num2)+1):
#     if(i%num1==0 and i%num2==0):
#         lcm=i
#         break
# print(lcm)    


