
class Book:
    def __init__(self,title,author,isbn,copies):
        self.title=title
        self.author=author
        self.isbn=isbn
        self.copies=copies
    
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Copies: {self.copies}")
    
    def borrow_book(self):
        if self.copies>0:
            self.copies-=1
            print("Book Borrowed Successfully")
        else:
            print("Book Unavailable")

    
    def return_book(self):
        
        self.copies+=1
        print("Book Returned Successfully")
        
        


