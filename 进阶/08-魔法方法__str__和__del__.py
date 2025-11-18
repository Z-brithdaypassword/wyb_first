class Car:      # Python类的命名, 遵循: 大驼峰命名法. 例如: HelloWorld
    # 魔法方法 __init__()完成, 对 属性 的初始化操作.
    def __init__(self, color, number):
        self.color = color
        self.number = number

    # 魔法方法 __str__(), 输出语句打印对象时, 会自动调用,输出该方法返回的结果， 一般用于打印对象的 各个属性值.
    # 这样就不是打印地址了
    def __str__(self):
        return f"汽车颜色: {self.color}, 轮胎数: {self.number}"

    # 魔法方法 __del__(), del删除对象的时候 或者 文件执行结束后, 会自动调用它, 用于: 释放资源.
    def __del__(self):
        print(f'{self} 对象被释放了!')


if __name__ == '__main__':
    c1 = Car('red', 5)
    print(c1)

