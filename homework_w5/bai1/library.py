class Book:

    def __init__(self, title, author):
        # Store data per instance so every book keeps its own state
        self.title = title
        self.author = author
        self._borrowed = False  # a new book is always "not borrowed"

    def describe(self):
        # Return (not print) the string so callers can reuse it
        return f"{self.title} — {self.author}"


if __name__ == "__main__":
    a = Book("Python cơ bản", "Linh")
    b = Book("Git thực hành", "Hà")
    print(a.describe())  # Python cơ bản — Linh
    print(b.describe())  # Git thực hành — Hà
