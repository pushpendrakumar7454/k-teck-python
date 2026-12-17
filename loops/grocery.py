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



stu = {
    "name": "rahul",
    "age": 40
}

stu.update({
    "course": "bca",
    "ravi": 80
})

print(stu)