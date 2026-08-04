# Magic Methods = Dunder methods (double underscore) __init__ , __str__ , __eq__
#                 They are automatically called by many pf Pythons built-in opertions
#                 They are developers to define or customize the behaviour of objects.

class Book:

    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"'{self.title}' by {self.author}"

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        return self.num_pages < other.num_pages

    def __gt__(self, other):
        return self.num_pages > other.num_pages

    def __add__(self, other):
        return f"{self.num_pages} + {other.num_pages}"

    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author

    def __getitem__(self, key):
        if key == "title":
            return self.title

        elif key == "author":
            return self.author

        elif key == "num_pages":
            return self.num_pages

        else:
            return f"Key {key} was not found"
        
book1 = Book("ok","nice", 400)
book2 = Book("op","science", 450)
book3 = Book("pp","qq", 480)


print("ok" in book1)
