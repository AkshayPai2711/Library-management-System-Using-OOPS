from book import Book
from member import Member
class Library :
    def __init__(self):
        self.books=[]
        self.members=[]

    def add_book(self,book):
        self.books.append(book)
        print("Book Added Successfully")
        
    def register_member(self,member):
        self.members.append(member)
        print("Member Registered Successfully")

    def show_books(self):
        if not self.books:
            print("No Books Available")
            return

        for book in self.books:
            book.display_info()

    def show_members(self):
        if not self.members:
            print("No Members Registered")
            return

        for member in self.members:
            member.display_info()
    
    def search_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                print("Book Found")
                book.display_info()
                return book
            
        
        print("Book Not Found")
        return None
            
    def borrow_book(self,title,member_id):
        for member in self.members:
            if member.member_id.lower()==member_id.lower():

                for book in self.books:
                    if book.title.lower()==title.lower():
                        if book.copies>0:
                            book.borrow_book()
                            member.borrowed_books.append(book.title)
                        
                            print(f"{member.name} borrowed {book.title}")
                            return

                        
                        print("Book Unavailable")
                        return

                print("Book Not Found")
                return

        print("Member Not Found")
    

    def return_book(self,title,member_id):
        for member in self.members:
            if member.member_id.lower() == member_id.lower():
                if title not in member.borrowed_books:
                    print("This member has not borrowed this book")
                    return
                for book in self.books:
                    if book.title.lower() == title.lower():

                        book.return_book()
                        member.borrowed_books.remove(book.title)

                        print(f"{member.name} returned {book.title}")
                        return
                print("Book Not Found")
                return
        print("Member Not Found")
        return
