class author:
    def __init__(self , author):
        self.__author=author
    def display(self):
        print(F"author = {self.__author}")
class book(author):
    def __init__(self, author,title):
        super().__init__(author)
        self.__title=title
    def display_b(self):
        super().display()
        print(f"title = {self.__title}")
ob=book("harry potter","jems bond")
ob.display_b()