class Member:
    def __init__(self,name,member_id):
        self.name=name
        self.member_id=member_id
        self.borrowed_books=[]

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Member ID: {self.member_id}")
        print(f"Borrowed Books: {self.borrowed_books}")

    
        