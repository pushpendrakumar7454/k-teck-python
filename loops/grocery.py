# products={
#     "karela":78,
#     "banana":60,
#     "apple":150,
#     "guvava":110
# }

# print('''
# Show all Choices
# 1.all products
# 2.add to cart
# 3.remove your products
# 4.view your products
# 5.total bill your prodcuts
# 6.exit

# ''')


# cart={}

# while True:
#     choice=(input("Enter your choice-: "))

#     if(choice=="1"):
#         for key,value in products.items():
#             print(key,":",value)
#     elif(choice=="2"):
#         item=input("Enter your item add to  cart-: ")

#         if item in products:
#             qty=int(input("Enter your qty-: "))
#             cart[item]=cart.get(item,0)+qty
#             print(item,"Add to cart")
#         else:
#             print("products is not availble")        
#     elif(choice=="3"):
#         item=input("enter your products remove now-: ") 

#         if item in cart:
#             del cart[item]
#             print(item,"remove item")
#         else:
#             print("this is products not exist") 
#     elif(choice=="4"):
#         if not  cart:
#             print("Cart empty") 
#         else:
#             for key,value in cart.items():
#                 print(key,":",value)            
#     elif(choice=="5"):
#         total=0
#         print("Total bill")

#         for item,qty in cart.items():
#             price=products[item]*qty
#             total=total+price
#             print(item,"X",qty,"=RS.",price)
#             print("total bill is",total) 

#     elif(choice=="6"):
#         print("Thanks for  shoping")
#         break






























# products={
#     "shirt":200,
#     "tshirt":100,
#     "pent":400,
#     "court":400
# }

# print('''
#      -----Show All choices-----
#           1. show all produtcs
#           2. Add to Cart
#           3. Remove to Cart
#           4. Show Your Cart Products
#           5. Total Price
#           6. Exit
# ''')

# cart={}
# while True:
#     choice=int(input("Enter your choice-: "))

#     if(choice==1):
#         for key,value in products.items():
#             print(key,":",value)
#     elif(choice==2):
#         item=input("add to cart-: ")
#         qty=int(input("ENter a qty-: "))

#         if item in products:
#             cart[item]=cart.get(item,0)+qty
#             print(item,"Add to cart")
#         else:
#             print("product is not availble")
#     elif(choice==3):
#         item=input("remove a item do you want-: ")
#         if item in cart:
#             del cart[item]
#             print(item,"is remove")
#         else:
#             print("item is not availble in cart")
#     elif(choice==4):
#        if cart:
#             for key,value in cart.items():
#                     print(key,":",value) 
#        else:
#            print("cart is empty")                   
#     elif(choice==5):
#         total=0
#         print("---total price---")
#         for item,qty in cart.items():
#            price=products[item]*qty
#            total=total+price
#            print(item,"X",qty,"=",price)
#            print("total",total)

#     elif(choice==6):
#         print("thansk for shoping")
#         break      
                  
                



                    

# plans = {
#     "basic": 99,
#     "standard": 199,
#     "premium": 299,
#     "unlimited": 399
# }

# balance = 500

# print("""
# ----- MOBILE RECHARGE SYSTEM -----

# 1. Show All Plans
# 2. Select Plan
# 3. Recharge
# 4. Check Balance
# 5. Exit
# """)

# while True:
#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         for key, value in plans.items():
#             print(key, ":", value)

#     elif choice == 2:
#         plan = input("Select your plan: ")

#         if plan in plans:
#             print(plan, "Plan Price:", plans[plan])
#         else:
#             print("Plan is not available")

#     elif choice == 3:
#         plan = input("Enter plan name: ")

#         if plan in plans:
#             price = plans[plan]

#             if balance >= price:
#                 balance = balance - price
#                 print("Recharge successful!")
#                 print("Remaining Balance:", balance)
#             else:
#                 print("Insufficient balance")

#         else:
#             print("Invalid plan")

#     elif choice == 4:
#         print("Your Balance:", balance)

#     elif choice == 5:
#         print("Thanks for using our service!")
#         break

#     else:
#         print("Invalid choice")
    


# account = {
#     "name": "Rahul",
#     "balance": 5000
# }

# print("""
# ----- BANK ACCOUNT SYSTEM -----

# 1. Check Balance
# 2. Deposit Money
# 3. Withdraw Money
# 4. Exit
# """)

# while True:
#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         print("Account Holder:", account["name"])
#         print("Current Balance:", account["balance"])

#     elif choice == 2:
#         amount = int(input("Enter deposit amount: "))

#         if amount > 0:
#             account["balance"] = account["balance"] + amount
#             print("Money deposited successfully!")
#             print("Current Balance:", account["balance"])
#         else:
#             print("Invalid amount")

#     elif choice == 3:
#         amount = int(input("Enter withdraw amount: "))

#         if amount > 0:
#             if amount <= account["balance"]:
#                 account["balance"] = account["balance"] - amount
#                 print("Money withdrawn successfully!")
#                 print("Remaining Balance:", account["balance"])
#             else:
#                 print("Insufficient balance")
#         else:
#             print("Invalid amount")

#     elif choice == 4:
#         print("Thank you for using our bank!")
#         break

#     else:
#         print("Invalid choice")











# plans={
#     "basic":99,
#     "standard":199,
#     "premium":299,
#     "unlimited":399
# }

# print('''
#      ---show your choice----
#      1.show recharge
#      2.select plan
#      3.recharge
#      4.check balance
#      5.exit  
# ''')


# balance=500

# while True:
#     choice=int(input("Enter a choice-: "))

#     if(choice==1):
#         for key,value in plans.items():
#             print(key,":",value)
#     elif(choice==2):
#         plan=input("select your plan name-: ")

#         if plan in plans:
#             print(plan,"plan price",plans[plan])
#         else:
#             print("plan is not availble")  
#     elif(choice==3):
#         plan=input("Enter plan name-: ")

#         if plan in plans:
#             price=plans[plan]

#             if balance>=price:
#                 balance=balance-price
#                 print("recharge succefull")
#                 print("remaning balance",balance)
#             else:
#                 print("insufficient balance")
#         else:
#             print("invalid plan")
#     elif(choice==4):
#         print("Now your balance",balance)
#     elif(choice==5):
#         print("thanks for using our service")
#         break
#     else:
#         print("invalid choice")




# plans={
#     "basic":99,
#     "standard":199,
#     "premium":299,
#     "unlimited":399
# }

# print('''
#      ---show your choice----
#      1.show recharge
#      2.select plan
#      3.recharge
#      4.check balance
#      5.exit
# ''')

# balance=500

# while True:
#     choice=int(input("Enter a choice-: "))

#     if(choice==1):
#         for key,value in plans.items():
#             print(key,":",value)

#     elif(choice==2):
#         price=int(input("Select your plan price-: "))

#         if price in plans.values():
#             print("Your selected plan price:",price)
#         else:
#             print("plan is not available")

#     elif(choice==3):
#         price=int(input("Enter recharge amount-: "))

#         if price in plans.values():

#             if balance>=price:
#                 balance=balance-price
#                 print("recharge successful")
#                 print("remaining balance",balance)
#             else:
#                 print("insufficient balance")
#         else:
#             print("invalid plan")

#     elif(choice==4):
#         print("Now your balance",balance)

#     elif(choice==5):
#         print("thanks for using our service")
#         break

#     else:
#         print("invalid choice")




# plans={
#     "basic":99,
#     "standard":199,
#     "premium":299,
#     "unlimited":399
# }

# balance=500

# print('''
#       Show all programs
#       1.show all plans
#       2.select your plan
#       3.recharge 
#       4.check balance
# ''')

# while True:
#     choice=int(input("Enter a choice-: "))

#     if(choice==1):
#         for key,value in plans.items():
#             print(key,":",value)
#     elif(choice==2):
#         plan=int(input("select your plan-: "))

#         if  plan in plans.values():
#             print("your selected plan price",plan)       
#         else:
#             print("plan is not availble")    
#     elif(choice==3):
#         plan=int(input("enter recharge amount-: "))

#         if plan in plans.values():
#             if(balance>=plan):
#                 balance=balance-plan
#                 print("recharge succefull")
#     elif(choice==4):
#         print("Now your balance",balance)            



# acount={
#     "name":"rahul",
#     "balance":500
# }

# print('''
#    ----Bank Acount system----
#    1.check balance
#    2.deposit amount
#    3.withdraw amount
#    4.exit
   
# ''')


# while True:
#     choice=int(input("Enter your choice-: "))

#     if(choice==1):
#         print("Account Holder",acount["name"])
#         print("Current Balance",acount["balance"])
#     elif(choice==2):
#         amount=int(input("Enter amount for deposit-: "))

#         if(amount>0):
#             acount["balance"]=acount["balance"]+amount
#             print("amount deposit succefully")
#         else:
#             print("invaid amount")        
#     elif(choice==3):
#         amount=int(input("Enter amount for withdraw-: "))
#         if(amount>0):
#             acount["balance"]=acount["balance"]-amount
#             print("amount withdraw succefully")
#         else:
#             print("invalid amount")    



# account = {}

# print("""
#     ----- BANK ACCOUNT SYSTEM -----
#     1. Create Account
#     2. Check Balance
#     3. Deposit Amount
#     4. Withdraw Amount
#     5. Change PIN
#     6. Show Account Details
#     7. Exit
# """)

# while True:

#     choice = int(input("Enter your choice: "))

#     if choice == 1:

#         if account:
#             print("Account already exists")

#         else:
#             name = input("Enter your name: ")
#             pin = int(input("Create your 4 digit PIN: "))

#             if pin >= 1000 and pin <= 9999:

#                 account["name"] = name
#                 account["pin"] = pin
#                 account["balance"] = 500

#                 print("Account created successfully!")

#             else:
#                 print("Please enter a valid 4 digit PIN")

#     elif choice == 2:

#         if account:
#             pin = int(input("Enter your PIN: "))

#             if pin == account["pin"]:
#                 print("Current Balance:", account["balance"])
#             else:
#                 print("Incorrect PIN")

#         else:
#             print("Please create your account first")

#     elif choice == 3:

#         if account:
#             pin = int(input("Enter your PIN: "))

#             if pin == account["pin"]:

#                 amount = int(input("Enter deposit amount: "))

#                 if amount > 0:
#                     account["balance"] = account["balance"] + amount
#                     print("Amount deposited successfully!")
#                     print("Current Balance:", account["balance"])

#                 else:
#                     print("Invalid amount")

#             else:
#                 print("Incorrect PIN")
#         else:
#             print("Please create your account first")

#     elif choice == 4:

#         if account:
#             pin = int(input("Enter your PIN: "))

#             if pin == account["pin"]:

#                 amount = int(input("Enter withdraw amount: "))

#                 if amount > 0:

#                     if amount <= account["balance"]:
#                         account["balance"] = account["balance"] - amount

#                         print("Amount withdrawn successfully!")
#                         print("Remaining Balance:", account["balance"])

#                     else:
#                         print("Insufficient balance")

#                 else:
#                     print("Invalid amount")

#             else:
#                 print("Incorrect PIN")

#         else:
#             print("Please create your account first")

#     elif choice == 5:

#         if account:
#             old_pin = int(input("Enter your old PIN: "))

#             if old_pin == account["pin"]:

#                 new_pin = int(input("Enter your new PIN: "))

#                 if new_pin >= 1000 and new_pin <= 9999:
#                     account["pin"] = new_pin
#                     print("PIN changed successfully!")

#                 else:
#                     print("Enter a valid 4 digit PIN")

#             else:
#                 print("Incorrect old PIN")

#         else:
#             print("Please create your account first")

#     elif choice == 6:

#         if account:
#             print("Account Holder:", account["name"])
#             print("Account Balance:", account["balance"])

#         else:
#             print("No account found")

#     elif choice == 7:
#         print("Thank you for using our bank!")
#         break

#     else:
#         print("Invalid choice")


# acount={}

# print('''
#    ----your bank detail---
#    1.create account
#    2.check balance
#    3.deposit amount
#    4.withdraw amount
#    5.pin change
#    6.check acount detail
#    7.exit
# ''')

# while True:
#     choice=int(input("Enter a choice-: "))

#     if(choice==1):
#         name=input("Enter your name-: ")
#         pin=int(input("Enter a pin-: "))
#         balance=int(input("Enter a balance-: "))

#         if(pin>999 and pin<9999):
#             acount["name"]=name
#             acount["pin"]=pin
#             acount["balance"]=balance
#             print("account created succefully")
#         else:
#             print("invalid pin")
#     elif(choice==2):
#         if(acount):
#             pin=int(input("Enter your pin-: "))
#             name=input("Enter your name-: ")
#             if(acount["pin"]==pin and acount["name"]==name):
#                 print("your current balance-:",acount["balance"])
#         else:
#             print("account is not exist")         
#     elif(choice==3):
#         if(acount):
#             pin=int(input("ENter your pin-: "))
#             name=input("Enter your name-: ")

#             if(acount["pin"]==pin and acount["name"]==name):
#                 amount=int(input("Enter a amount-: "))
#                 if(amount>0):
#                     acount["balance"]=acount["balance"]+amount
#                     print("amount deposit succefully")
#                 else:
#                     print("invalid amount")
#             else:
#                 print("invalid pin")            
#         else:
#             print("account not exist")
#     elif(choice==4):
#         if(acount):
#             pin=int(input("Enter your pin-: "))
#             name=input("Enter your name-: ")

#             if(acount["pin"]==pin and acount["name"]==name):
#                 amount=int(input("enter withdraw amount-:"))
#                 if(amount>0):
#                     acount["balance"]-=amount
#                     print("amount withdraw succefully")
#                 else:print('amount is wrong')
#             else:print("pin in correct")        
#         else:
#             print("acount not exist")                
#     if(choice==5) :
#         if(acount):
#             oldpin=int(input("ENter your oldpin-:"))
#             if(acount["pin"]==oldpin):
#                 newPin=int(input("Enter your new pin-: "))
#                 acount["pin"]=newPin
#                 print("your new pin",newPin)
#             else:
#                 print("pin incorrect")
                    
#         else:
#             print("acount not exist")       

#     elif(choice==6):
#         if(acount):
#             print("-----your account detail------")
#             print("acount holder name",acount['name'])
#             print("your corrent balance",acount["balance"])
#         else:
#             print("acount nor exist")  
# 
# 
# num=[]

# for i in range(1,11):
#     num=num+[i]
# print(num)    


# for i in range(1,6):
#     for j in range(0,i):
#         print("*",end=' ')
#     print()    

# for i in range(1,6):
#     for j in range(1,6):
#         if(j<=i):
#             print("*",end=" ")
#         else:
#             print(" ",end="") 
#     print()        


# for i in range(1,6):
#     for j in range(1,6):
#         if(j>=i):
#           print("* ",end="")
#         else:

#             print("  ",end="")
#     print()        

# for i in range(1,6):
#     for j in range(0,6-i):
#         print("* ",end="")
#     print()    


# for i in range(1,6):
#     for j in range(1,6):
#         if(j<=6-i):
#             print("* ",end="")
#         else:
#             print(" ",end="")
#     print()


# for i in range(1,6):
#     for j in range(1,6):
#         if j >= 6-i:
#             print("* ",end="")
#         else:
#             print("  ",end="")
#     print()


# for i in range(1,6):
#     for j in range(1,6):
#         if(j>=6-i):
#             print("* ",end="")
#         else:
#             print("  ",end="")
#     print()            



# num=[1,2,3,4,5,6]

# my_list=[]

# for i in num:
#     if(i!=3):
#         my_list=my_list+[i]

# print(my_list)


# l=[12,3,4,56]

# for i in l:
#     print(i)


# f = [3, 4, 5, 34,34, 56, 56]

# l = 0
# sl = 0

# for i in f:
#     if i > l:
#         sl = l
#         l = i
#     elif i > sl and i != l:
#         sl = i
# print(l)
# print(sl)



# for i in range(1,5):
#     for j in range(1,8):
#         if(j>=5-i and j<=3+i):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()             


# for i in range(1,5):
#     for j in range(1,8):
#         if(j>=i and j<=8-i):
#             print("*",end=" ")
#         else:  
#             print(" ",end=" ")
#     print()          

# for i in range(1, 5):
#     for j in range(1, 8-i):
#         print("*", end=" ")
#     print()



# for i in range(1, 5):
#     for j in range(1, i):
#         print(" ", end=" ")

#     for j in range(0, 9-2*i):
#         print("*", end=" ")

#     print()




# import random

# user_score = 0
# computer_score = 0

# for i in range(1, 6):

#     print("Attempt", i)

#     user = input("Enter rock, paper or scissor: ").lower()

#     computer = random.choice(["rock", "paper", "scissor"])

#     print("Computer choice:", computer)

#     if user == computer:
#         print("Match Draw")

#     elif user == "rock" and computer == "scissor":
#         print("User Wins")
#         user_score += 1

#     elif user == "paper" and computer == "rock":
#         print("User Wins")
#         user_score += 1

#     elif user == "scissor" and computer == "paper":
#         print("User Wins")
#         user_score += 1

#     else:
#         print("Computer Wins")
#         computer_score += 1

# print("\n----- FINAL RESULT -----")

# print("User Score:", user_score)
# print("Computer Score:", computer_score)

# if user_score > computer_score:
#     print("Congratulations! You Win the Game")

# elif computer_score > user_score:
#     print("Computer Wins the Game")

# else:
#     print("Game Draw")


# An Armstrong Number is a number in which the sum of each digit raised to the power of the total number of digits is equal to the original number.
# num=int(input("ENter your number-: "))
# temp=num
# arm=0
# count=len(str(num))

# while(num>0):
#     d=num%10
#     arm=arm+d**count
#     num=num//10

# if(arm==temp):
#     print("arm")
# else:
#     print("not")        



# num=int(input("Enter your number-: "))
# temp=num
# check=num
# arm=0
# count=0
# while(num>0):
#    count=count+1
#    num=num//10

# while(temp>0):
#    digit=temp%10
#    arm=arm+digit**count
#    temp=temp//10
# if(check==arm):
#    print("arm")
# else:
#    print("not")      

   
# A Strong Number is a number in which the sum of the factorial of each digit is equal to the original number.

# किसी संख्या के प्रत्येक अंक का Factorial निकालकर उनका योग करने पर यदि वही मूल संख्या प्राप्त हो, तो उसे Strong Number कहते हैं।

# num=int(input("Enter your number-: "))

# temp=num
# strong=0

# while(temp>0):
#     d=temp%10
#     fact=1
#     for i in range(1,d+1):
#         fact=fact*i
#     strong=strong  +fact
#     temp=temp//10

# if(strong==num):
#     print("strong")
# else:
#     print("not")          




# num = int(input("Enter your number: "))
# temp = num
# check = num
# strong = 0

# while temp > 0:
#     digit = temp % 10
#     fact = 1
#     i = 1

#     while i <= digit:
#         fact = fact * i
#         i = i + 1

#     strong = strong + fact
#     temp = temp // 10

# if check == strong:
#     print("Strong Number")
# else:
#     print("Not Strong Number")


# l = [1, 2, 33, 4, 2, 3, 2]

# fre = {}

# for i in l:
#     if i in fre:
#         fre[i] = fre[i] + 1
#     else:
#         fre[i] = 1

# print(fre)



# p="programmingggggggg"
# fre={}

# for i in p:
#     if i in fre:
#         fre[i]+=1
#     else:
#         fre[i]=1
# print(fre)            