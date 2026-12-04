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

    def area(self):
        return self._size * self._size


class Circle(Shape):

    def area(self):
        return math.pi * self._size ** 2


if __name__ == "__main__":
    print(Square(3).size)

    try:
        Circle(0)
    except ValueError as e:
        print("ValueError:", e)

    try:
        Shape(3)
    except TypeError as e:
        print("TypeError:", e)
