
orders = 35

if (orders >= 50):
    print ("Free Delivery: NO")
    print ("Delivery Fee: 0")
else:
    print ("Not Delivery: YES")
    print ("Delivery Fee: 10")

total = 0
if (orders >= 50):
    total = orders
else:
    total = orders + 10
print (f"Total: {total}")



