import math
from abc import ABC, abstractmethod


class Shape(ABC):

    def __init__(self, size):
        if size <= 0:
            raise ValueError("Size must be greater than 0")
        self._size = size

    @property
    def size(self):
        return self._size

    @abstractmethod
    def area(self):
        pass


class Square(Shape):

    def __init__(self, side):
        super().__init__(side)

    def area(self):
        return self._size * self._size


class Circle(Shape):

    def __init__(self, radius):
        super().__init__(radius)

    def area(self):
        return math.pi * self._size ** 2


class EquilateralTriangle(Shape):

    def __init__(self, side):
        super().__init__(side)

    def area(self):
        return math.sqrt(3) / 4 * self._size ** 2


def total_area(shapes):
    return sum(shape.area() for shape in shapes)


if __name__ == "__main__":
    print(round(total_area([Square(3), Circle(2)]), 2))
    print(total_area([]))
    print(round(total_area([Square(3), Circle(2), EquilateralTriangle(2)]), 2))
