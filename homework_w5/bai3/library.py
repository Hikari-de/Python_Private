class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self._borrowed = False
        self._history = []

    @property
    def is_borrowed(self):
        return self._borrowed

    @property
    def history(self):
        return list(self._history)

    def describe(self):
        return f"{self.title} — {self.author}"

    def borrow(self):
        if self._borrowed:
            return False
        self._borrowed = True
        self._history.append("borrow") 
        return True

    def return_book(self):
        if not self._borrowed:
            return False
        self._borrowed = False
        self._history.append("return")  
        return True


if __name__ == "__main__":
    a = Book("Python cơ bản", "Linh")
    b = Book("Git thực hành", "Hà")

    print(a.borrow())      
    print(a.borrow())      
    print(b.is_borrowed)    
    print(a.return_book())  
    print(a.is_borrowed)  
    print(a.return_book())   

    print(a.history)        
    print(b.history)        
