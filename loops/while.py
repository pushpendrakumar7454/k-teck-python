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
