class Car():
    def __init__(self, color, speed):
        self.speed = "没有"
        self.color = '没有'


if __name__ == '__main__':
    c1 = Car('blue', 1)
    c1.speed = 1
    c1.color = 'blue'
    print(c1.speed, c1.color, c1)
