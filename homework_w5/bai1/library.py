class Book:

    def __init__(self, title, author):

        self.title = title
        self.author = author
        self._borrowed = False  

    def describe(self):
        return f"{self.title} — {self.author}"


if __name__ == "__main__":
    a = Book("Python cơ bản", "Linh")
    b = Book("Git thực hành", "Hà")
    print(a.describe())  
    print(b.describe())  
