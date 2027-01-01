class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)

b1 = Book("Wings of Fire", "A.P.J. Abdul Kalam")

b1.display()