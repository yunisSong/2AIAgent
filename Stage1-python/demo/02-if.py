cars = ['audi', 'bmw', 'toyota', 'subaru']
for car in cars:
    if car == 'bmw':
        print(car.upper()) # BMW
    else:
        print(car.title()) # Audi Toyota Subaru

# 多个条件
age = 19
age1 = 17

if age >= 18 and age1 >= 18:
    print("You are both adults.")
if age >= 18 or age1 >= 18:
    print("At least one of you is an adult.")

if age < 18:
    print("You are a minor.")
elif age < 65:
    print("You are an adult.")
else:
    print("You are a senior.")

# 检查特定值是否包含在列表中
requested_toppings = ['mushrooms', 'extra cheese']
if 'mushrooms' in requested_toppings:
    print("Adding mushrooms.")
if 'pepperoni' in requested_toppings:
    print("Adding pepperoni.")
if 'extra cheese' in requested_toppings:
    print("Adding extra cheese.")
print("\nFinished making your pizza!")

# 检查特定值是否不包含在列表中
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'
if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
