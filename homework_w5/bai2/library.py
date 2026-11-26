class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author

        self._borrowed = False

    @property
    def is_borrowed(self):
        return self._borrowed

    def describe(self):
        return f"{self.title} — {self.author}"

    def borrow(self):
        if self._borrowed:
            return False
        self._borrowed = True
        return True

    def return_book(self):
        if not self._borrowed:
            return False
        self._borrowed = False
        return True


if __name__ == "__main__":
    a = Book("Python cơ bản", "Linh")
    print(a.borrow())       # True
    print(a.is_borrowed)    # True (property: no parentheses)
    print(a.borrow())       # False
