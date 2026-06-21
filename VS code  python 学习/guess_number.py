import random

target = random.randint(1,100)
attempts = 0 
guess = None

while guess != target:
   try:
      guess = int(input("猜一个1-100之间的数字："))
      attempts += 1
      if guess < target:
         print("太小了")
      elif guess > target:# 包文程 是个小猪🐖
         print("太大了")
      else:
         print(f"恭喜!猜了{attempts}次")
   except ValueError:
     print("请输入整数")
