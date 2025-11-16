from read_str_for_dict import TxtForDict as tf
book = tf("book.txt")
try:    # 出现bug， 文件为空时下标索引出现问题，try一下
    book_id_count = book[len(book)-1]['编号']   # 调用函数将文本内容转化为列表套字典，并且在列表中找到最后一位编号, 这是为了防止在添加书籍时每次都添加的是编号1的问题
except IndexError:
    book_id_count = 0


"""添加书籍"""


def add_info():  # 添加书籍的函数
    global book  # 创建图书列表
    global book_id_count  # 这是编号
    while True:  # 这个循环是为了判断要不要重新运行这个函数，判断语句在函数最后面
        book_id_count += 1  # 每次编号加一
        book_name = input("输入书本名字:")
        try:
            book_price = float(input("输入书本价格:"))  # 输入价格时判断有没有出错
        except ValueError:
            print("程序已结束，请输入正确的数字！")
            return

        book_hire_state = input('输入"t"选择出租书籍，输入"f"选择不出租书籍:')  # 新定义一个变量让用户选择Ture或者False
        if book_hire_state == "t":
            book_hire_state = "是"
        elif book_hire_state == "f":
            book_hire_state = "否"
        else:
            book_hire_state = "否"
        book_dict = {
            "编号": book_id_count,  # 编号
            "书名": book_name,  # 书名
            "价格": book_price,  # 价格
            "出租状态": book_hire_state  # 出租状态
        }
        book.append(book_dict)  # 向book列表里面传入字典book_dict
        print("添加成功!")
        print()

        add_continue = input('继续添加书籍点"t"，结束点："f"')  # 添加成功后，问一下要不要继续添加书籍
        if add_continue == "t":
            continue
        if add_continue == "f":
            break
    with open("book.txt", "w", encoding="utf-8") as f:  # 将增加的数据写入txt
        for book_dict in book:
            f.write(f"{book_dict}\n")


"""删除书籍"""


def delete_info():
    delete_book_id_count = input("输入你想删除书籍的编号：")
    try:
        delete_book_id_count = int(delete_book_id_count)
    except ValueError:
        print("请输入正确的编号！")
        return
    for i in book:  # 遍历book列表
        if delete_book_id_count == i["编号"]:  # 找到列表中的，字典键值为0的值
            if i["出租状态"] == "是":
                print("书籍已借出,暂无法删除")
            else:
                book.remove(i)
                print("删除成功")
                with open("book.txt", "w", encoding="utf-8") as f:  # 将修改好的数据写入文件
                    for book_dict in book:
                        f.write(f"{book_dict}\n")


"""修改书籍"""


def update_info():
    update_book_id_count = input("输入要修改的编号：")
    try:
        update_book_id_count = int(update_book_id_count)
    except ValueError:
        print("输入正确的编号")
        return

    update_book_field = input("输入要修改的字段是（书名）,（价格）还是(出租状态)：")
    if update_book_field == "书名":
        d = input("请输入你要把他修改成什么：")
        book[update_book_id_count - 1]["书名"] = d  # 将字段修改成用户输入的内容

    if update_book_field == "价格":
        d = float(input("请输入你要把他修改成什么："))
        book[update_book_id_count - 1]["价格"] = d  # 将字段修改成用户输入的数字

    if update_book_field == "出租状态":
        book_hire_state = input('输入"t"选择出租书籍，输入"f"选择不出租书籍:')  # 新定义一个变量让用户选择Ture或者False
        if book_hire_state == "t":
            book[update_book_id_count - 1]["出租状态"] = True
        elif book_hire_state == "f":
            book[update_book_id_count - 1]["出租状态"] = False

    with open("book.txt", "w", encoding="utf-8") as f:  # 将修改好的数据写入文件
        for book_dict in book:
            f.write(f"{book_dict}\n")


"""查找书籍"""


def search_info():
    search_book_name = input("请输入你要查询的书籍名字:")
    for book_dict in book:  # 找到列表里的字典
        if book_dict["书名"] == search_book_name:  # 字典里面的书名字段和用户对比
            for key, value in book_dict.items():  # 遍历字典，格式化输出
                print(f'{key}:{value}', end="\t")  # 格式化输出
            print()  # 换行，以免影响book整体的输出
            return
    print("没找到")
    return


"""查询所有书籍"""


def search_all():
    for book_dict in book:
        for key, value in book_dict.items():
            print(f'{key}:{value}', end="\t")
        print("")


"""打印提示界面 (1-6 的数字)，以及 1-6 个数字分别代表的操作"""


def print_info():

    # 打印操作菜单
    print("\n===== 图书管理系统 =====")
    print("1. 添加书籍")
    print("2. 删除书籍")
    print("3. 修改书籍")
    print("4. 查找书籍")
    print("5. 查看所有书籍")
    print("6. 退出系统")
    print("======================")

    try:
        user_choice = int(input("请输入1-6的数字选择操作："))
    except ValueError:
        print("输入错误，请输入1-6之间的数字！")
        return True  # 输入错误仍继续循环

    # 根据用户选择执行对应操作，并返回循环控制值
    if user_choice == 1:
        add_info()
        return True  # 继续循环
    elif user_choice == 2:
        delete_info()
        return True  # 继续循环
    elif user_choice == 3:
        update_info()
        return True  # 继续循环
    elif user_choice == 4:
        search_info()
        return True  # 继续循环
    elif user_choice == 5:
        search_all()
        return True  # 继续循环
    elif user_choice == 6:
        print("退出系统！")
        return False  # 终止循环
    else:
        print("输入错误，请输入1-6之间的数字！")
        return True  # 输入错误仍继续循环


"""打印提示界面，让管理员登录账号和密码"""

if __name__ == '__main__':
    while True:
        if not print_info():
            break
