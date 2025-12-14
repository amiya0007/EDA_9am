#Define the menu of resturant
menu = {
    'pizza':40,
    'pasta':50,
    'ruti':10,
    'cofee':80,
    'salad':20,
}
print(menu)
#greet
print("welcome python resturant")
print("pizza:40\npasta:50\nruti:10\ncofee:80\nsalad:20")
order_total=0

item_1=input("enter the name of item you want to order:")
if item_1 in menu:
    order_total += menu[item_1]
print(f"your item{item_1}has been added to your order")
else:
print(f"ordered item {item_1}is not available yet!")

another_order = input ("do you want to add another item?(yes/no)")
if another_order == "yes":
   item_2 = input("enter the name of second item=")
   if item_2 in menu:
      order_total += menu[item_2]
      print(f"item{item_2} has been added to order")
   else:
      print(f"order item{item_2} is not available!")
print(f"the total amount of item to pay is{order_total}")