# Ask how many apples
apples = int(input("How many apples do you want? "))

# Basket 
basket = 0

# Put apples one by one
for i in range(1, apples +1):
    basket = basket +1
    print("Added apple",i)

# total apples
print("You have",basket,"apples in your basket")
