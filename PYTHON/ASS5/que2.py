product={'pencil' : 100 , 'pen' : 200 , 'refill' : 500 }

    
name=input("which product you want to purchase : ")
qty=int(input("quantity : "))
if name=='pencil':
    if qty>100:
        print("product out of stock ")
    else:
        product['pencil']=product['pencil']-qty
        print("order placed!!")
        print(f"available pencils : {product['pencil']}")
elif name=='pen':
    if qty>100:
        print("product out of stock ")
    else:
        product['pen']=product['pen']-qty
        print("order placed!!")
        print(f"available pen : {product['pen']}")
elif name=='refill':
    if qty>100:
        print("product out of stock ")
    else:
        product['refill']=product['refill']-qty
        print("order placed!!")
        print(f"available refill : {product['refill']}")
else:
    print("invalid input!!")