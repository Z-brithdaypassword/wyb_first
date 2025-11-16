# 这个函数是为了取出txt里面的所有行并且转换为列表嵌套字典的形式
def TxtForDict(txt):
    book_list = []
    with open(txt, "r", encoding="utf-8") as file:
        for line in file.readlines():
            line = line.strip()  # 去除换行符和空格
            book_dict = eval(line)
            book_list.append(book_dict)
        return book_list



