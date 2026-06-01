from operator import add

class Point:
    def __init__(self,x, y):
        self.x = x
        self.y = y

    def set_x(self, x):
        self.x = x

    def set_y(self, y):
        self.y = y

    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def obj_equal(self, other):
        return self.x == other.x and self.y == other.y

    def __add__(self, c):
        self.x = self.x + c.x
        self.y = self.y + c.y
        print(" new value of x is : {} & new value of y is : {}".format(self.x, self.y))

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def point_details(self):
        print("x is : {} & y is: {}".format(self.x, self.y))

p1 = Point(1, 2)
p1.point_details()
# p1.set_x(5)
# p1.set_y(10)
# p1.point_details()

p12 = Point(1, 2)
result = p1.__eq__(p12)
print(result)

p1.__add__(p12)


n = 100
m = 234
add(n,m)