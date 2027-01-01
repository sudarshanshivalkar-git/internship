class Author:
    def __init__(self, name):
        self.name = name

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print("Book Title:", self.title)
        print("Author Name:", self.author.name)

a1 = Author("A.P.J. Abdul Kalam")

b1 = Book("Wings of Fire", a1)

b1.display()