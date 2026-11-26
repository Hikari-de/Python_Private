class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self._borrowed = False
        # Created inside __init__ so each book gets a separate list
        # (a class-level list would be shared by all books)
        self._history = []

    @property
    def is_borrowed(self):
        return self._borrowed

    @property
    def history(self):
        # Return a copy so outside code cannot modify the internal list
        return list(self._history)

    def describe(self):
        return f"{self.title} — {self.author}"

    def borrow(self):
        if self._borrowed:
            return False
        self._borrowed = True
        self._history.append("borrow")  # record successful actions only
        return True

    def return_book(self):
        if not self._borrowed:
            return False
        self._borrowed = False
        self._history.append("return")  # record successful actions only
        return True


if __name__ == "__main__":
    a = Book("Python cơ bản", "Linh")
    b = Book("Git thực hành", "Hà")

    print(a.borrow())        # True
    print(a.borrow())        # False
    print(b.is_borrowed)     # False -> b is unaffected by a
    print(a.return_book())   # True
    print(a.is_borrowed)     # False
    print(a.return_book())   # False

    print(a.history)         # ['borrow', 'return']
    print(b.history)         # []
