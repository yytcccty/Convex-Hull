import random


class node:
    def __init__(self):
        self.x = random.random()
        self.y = random.random()


if __name__ == '__main__':
    n = 10
    points = [node() for _ in range(n)]
    print(points[5].x)
