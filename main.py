from 图书管理系统 import *
from read_str_for_dict import TxtForDict

start = True    # 控制代码是否启动
account_index = "admin"
password_index = "admin"
for input_count in range(3):
    account = input("请输入账号")
    password = input("请输入密码")
    if account == account_index and password == password_index:
        print("登录成功")
        break
    else:
        if input_count < 2:
            print("账号或密码错误，请重试")
        else:
            print("错误次数达上限")
            start = False

while start:
    book_dict = TxtForDict("book.txt")
    if not print_info():
        break
