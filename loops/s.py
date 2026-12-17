products={
    "banana":60,
    "apple":120,
    "guvava":40,
    "gehu":120
}

print('''
  All choices Here
  1.show all products
  2.add to cart
  3.remove to cart
  4.show cart products
  5.show total bill
  6.exit
''')


cart={}
while True:
    choice=int(input("Enter your choice-: "))

    if(choice==1):
        for key,value in products.items():
                print(key,":",value)
    elif(choice==2):
         item=input("Enter your item you want to add-: ")
         if item in products:
           qty=int(input("enter youe qty-: "))
           cart[item]=cart.get(item,0)+qty
           print(item,"add to cart")
         else:
              print("product is not availble")            


    elif(choice==3):
         item=input("enter your item you want to rmove-: ")          
         if item in cart:
           del cart[item] 
           print(item,"remove item")  
           
         else:   
              print("products is not availble in cart")
    elif(choice==4):
        if not cart:
            print("product is not availble")
        else:
            for key,value in cart.items():
                print(key,":",value) 
    elif(choice==5):
        total=0
        print("----------Total bill--------")
        for item,qty in cart.items():
            price= products[item]*qty
            total=total+price
            print(item,"X",qty,"=","Rs.",price)
            print("total bill",total)
    elif(choice==6):
       print("thanks for shoping")
       break                                