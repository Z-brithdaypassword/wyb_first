class pig:
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight

    def __str__(self):
        return f'{self.name}的体重是{self.weight}'

    def __del__(self):
        print("释放资源了")

    def eat(self):
        self.weight += 2

    def run(self):
        self.weight -= 0.5

if __name__ == '__main__':
    name1 = pig("小明", 100)
    name1.eat()
    name1.run()

    print(name1)