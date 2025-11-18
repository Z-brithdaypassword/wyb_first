"""
三个格式没有任何区别
格式:
    1. 定义类的格式.
        class 类名:
            pass    # 跳过的意思

        class 类名():
            pass

        class 类名(object):
            pass
"""


# 需求: 定义汽车类, 有 跑的功能, 创建汽车类对象, 并调用跑的行为.
# 1. 定义类.
# 格式1
class Car1:
    # 定义跑的功能
    def run(self):  # self代表: 本类当前对象的引用
        print('汽车会跑.')


# # 格式2
# class Car2():
#     def run(self):  # self代表: 本类当前对象的引用, 下个视频详解, 目前先了解.
#         print('汽车会跑.')
#
#
# # 格式3
# class Car3(object):      # object是所有类的父类, 所有的类都直接或者间接继承自object.
#     # 定义跑的功能, 充当动词, 即: 行为.
#     def run(self):  # self代表: 本类当前对象的引用
#         print('汽车会跑.')

if __name__ == '__main__':
    # 对象名 = 类名（）
    c1 = Car1()
    # 调用行为
    c1.run()
    # 谁调用,self就是谁
    # 这里的self是c1
