#dic and conditional statement 
# define the menu of restaurant
# we put dic value like key and value
menu={
    'Pizza':50,
    'Pasta':40,
    'Burger':60,
    'Salad':40,
    'Coffee':80,
    'Sanwich':80,
}
#Greet
print('Welcome to PYTHON Restaurant')
print('Pizza: RS50\nPasta: Rs40\nBurger: Rs60\nSalad: RS40\n' \
'Coffee: Rs80\nSanwich: Rs80')

order_total = 0
# ex:- 80+70=150

item_1=input('Enter the name of item you want to order = ')

# take user item and check find item is avaialable or not 
if item_1 in menu:
    order_total += menu[item_1] #0 + 50
    print(f"Your item {item_1} has been added to your order list")

else:
    print(f"Ordered item {item_1} is not avaialable yet")
# user want to another item
another_order = input("Do you want to add another item? (Yes/No) ")
if another_order == "Yes":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu: 
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to order")
    else:
        print(f"Ordered item {item_2} has added to order")

print(f'The Total amount of item to pay is {order_total}')

 