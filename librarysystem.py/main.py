from book import Book
from member import Member
from library import Library
from library import Library
library=Library()
while True:
    print("""===== Hello WELCOME TO PAI'S LIBRARY =====
1. ADD BOOK
2. REGISTER MEMBER
3. SHOW BOOKS
4. SEARCH BOOKS
5. BORROW BOOK
6. RETURN BOOK
7. EXIT
""")

    try:
        choice = int(input("Enter the task you want to perform: "))

        if choice == 1:
            title=str(input("Enter Book Title:\n"))
            author=str(input("Enter Author Name:\n"))
            isbn=str(input("Enter ISBN:\n"))
            copies=int(input("Enter Of Number of copies:\n"))

            book=Book(title,author,isbn,copies)
            library.add_book(book)

        elif choice == 2:
            name = input("Enter Member Name: ")
            member_id = input("Enter Member ID: ")

            member = Member(name, member_id)
            library.register_member(member)

        elif choice == 3:
            library.show_books()

        elif choice == 4:
            title=input("Enter Book Title:\n")
            library.search_book(title)

        elif choice == 5:
            title=input("Enter Book Title you want to borrow:\n")
            member_id=input("Enter Your Member ID")
            library.borrow_book(title,member_id)

        elif choice == 6:
            title=input("Enter Book Title you want to Return:\n")
            member_id=input("Enter Your Member ID")
            library.return_book(title,member_id)
            

        elif choice == 7:
            print("Thank You")
            break

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a number only.")




  