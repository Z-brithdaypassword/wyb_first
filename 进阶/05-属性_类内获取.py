"""
案例: 演示在 类外定义 和 获取 属性.

格式:
    添加属性   对象名.属性名 = 属性值
    获取属性   对象名.属性名

添加属性值
    c1.color = "red"
获取属性值
    类外：c1.color
    类外：self.color
"""

# 案例: 定义汽车类, 在类外给汽车对象 设置属性, 颜色=红色, 轮胎 = 4, 获取属性值并打印.


# 1. 定义汽车类.
class Car():
    # 2. 定义 run() 函数.
    def run(self):
        print('汽车会跑!')

    # 定义show方法，获取对象的属性值，并打印
    def show(self):
        print(f'汽车颜色：{self.color}', f'汽车轮胎数:{self.num}')
        # 只打印self，只有地址，打印self.color,才有颜色

if __name__ == '__main__':
    # 3. 创建汽车类的 对象.
    c1 = Car()
    # 4. 调用类的行为.
    c1.run()

    # 5. 设置类的属性.
    c1.color = 'Red'    # 汽车颜色: 红色
    c1.num = 4          # 汽车轮胎数: 4

    # 6. 获取类的属性.
    print(f'汽车颜色: {c1.color}\n轮胎数: {c1.num}')
    print('-' * 20)
    c1.show()
