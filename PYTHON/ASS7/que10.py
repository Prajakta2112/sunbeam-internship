class book:
    def __init__(self , title:str , author):
        self.__title=title
        self.__author=author
    def print_record(self):
        print(f"title = {self.__title}")
        print(f"author = {self.__author}")

p1=book("abdhdbf" , "ahdia")
p1.print_record()