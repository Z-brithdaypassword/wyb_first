class Car():
    def run(self):
        print("我是run")
        print("汽车会跑")

    def word(self): # 谁调用,self就是谁
        print("我是work")
        self.run()  # 调用run
        print("工作结束")


if __name__ == '__main__':
    # 创建对象
    c1 = Car()  # 这里的self是c1
    # 调用word函数
    c1.word()
    print("-" * 20)
    c2 = Car()
    c2.word()
