# list 列表
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles) # ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[0]) # trek

bicycles[0] = 'giant'
print(bicycles) # ['giant', 'cannondale', 'redline', 'specialized']
bicycles.append('merida')
print(bicycles) # ['giant', 'cannondale', 'redline', 'specialized', 'merida']
bicycles.insert(0, 'trek')
print(bicycles) # ['trek', 'giant', 'cannondale', 'redline', 'specialized', 'merida']
del bicycles[0]
print(bicycles) # ['giant', 'cannondale', 'redline', 'specialized', 'merida']
popped_bicycle = bicycles.pop()
print(popped_bicycle) # merida
print(bicycles) # ['giant', 'cannondale', 'redline', 'specialized']
bicycles.remove('cannondale')
print(bicycles) # ['giant', 'redline', 'specialized']

# sort() 方法永久排序列表
bicycles.sort()
print(bicycles) # ['giant', 'redline', 'specialized']
bicycles.sort(reverse=True)
print(bicycles) # ['specialized', 'redline', 'giant']

# sorted() 函数临时排序列表 不会改变原列表
print(sorted(bicycles)) # ['giant', 'redline', 'specialized']
print(bicycles) # ['specialized', 'redline', 'giant']

# reverse() 方法永久反转列表 不会排序列表 只是index反转
bicycles.reverse()
print(bicycles) # ['giant', 'redline', 'specialized']

# len() 函数返回列表的长度
print(len(bicycles)) # 3

# 遍历列表
for bicycle in bicycles:
    print(bicycle) # giant redline specialized

# range 函数生成数字列表
for value in range(1, 5):
    print(value) # 1 2 3 4
numbers = list(range(1, 6))
print(numbers) # [1, 2, 3, 4, 5]
even_numbers = list(range(2, 11, 2))
print(even_numbers) # [2, 4, 6, 8, 10]
squares = []
for value in range(1, 11):
    squares.append(value**2)
print(squares) # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(min(digits)) # 1
print(max(digits)) # 9
print(sum(digits)) # 45
squares = [value**2 for value in range(1, 11)]
print(squares) # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# 列表解析
squares = [value**2 for value in range(1, 11)]
print(squares) # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# 切片
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[0:3]) # ['charles', 'martina', 'michael']
print(players[1:4]) # ['martina', 'michael', 'florence']
print(players[:4]) # ['charles', 'martina', 'michael', 'florence']
print(players[2:5]) # ['michael', 'florence', 'eli']
print(players[2:-3]) # []
print(players[-3:]) # ['michael', 'florence', 'eli']
for player in players[:3]:
    print(player.title()) # Charles Martina Michael

# 复制列表
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]
my_foods.append('cannoli')
friend_foods.append('ice cream')
print(str(my_foods)) # ['pizza', 'falafel', 'carrot cake', 'cannoli']
print(str(friend_foods)) # ['pizza', 'falafel', 'carrot cake', 'ice cream']

# 元组 元组是不可变的列表
dimensions = (200, 50) 
print(dimensions[0]) # 200
print(dimensions[1]) # 50

