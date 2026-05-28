print("Hello, World!")

message = "Hello, Python!"
print(message)


name = "ada lovelace"
print(name.title()) # Ada Lovelace
print(name.upper()) # ADA LOVELACE
print(name.lower()) # ada lovelace


# 字符串拼接
first_name = "ada"
last_name = "lovelace"
full_name = first_name + " " + last_name
print(full_name) # ada lovelace

# 数字和字符串 str() 函数将数字转换为字符串
age = 30
message = "Happy " + str(age) + "rd Birthday!"
print(message) # Happy 30rd Birthday!

# 使用制表符或换行符来添加空白
print("Python\tProgramming") # Python	Programming
print("Python\nProgramming") # Python
                             # Programming

# 删除空白
name = "  Alice  "
print(name.strip()) # Alice
print(name.lstrip()) # Alice  
print(name.rstrip()) #   Alice

# f-string
age = 30
message = f"Happy {age}rd Birthday!"
print(message) # Happy 30rd Birthday!

# 练习：创建一个变量，存储一个人的名字，并打印出一个问候语。
name = "Alice"
greeting = f"Hello, {name}!"
print(greeting) # Hello, Alice!

# 练习：创建一个变量，存储一个人的年龄，并打印出一个消息，说明这个人多大了。
age = 25
message = f"You are {age} years old."
print(message) # You are 25 years old.


# list 列表
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles) # ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[0]) # trek
