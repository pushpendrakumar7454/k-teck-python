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
    