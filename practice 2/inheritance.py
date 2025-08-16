class User:
    #created a main user file
    #defining init function
    def __init__(self,name,email):
        self.name=name
        self.email=email
    
    #defining a display method
    def display(self):
        print(f"Hi {self.name} your email address is {self.email}")

    pass

class PremiumUser(User):
    #creating a main init function for PremiumUser
    def __init__(self,name,email,membership_level):
        super().__init__(name,email)
        self.membership_level=membership_level
    
    def display(self):
        super().display()
        print(f"Membership Status is {self.membership_level}")

User1=User("Kamal","kamalsahota@g.com")
User1.display()

print("")

user2=PremiumUser("Rohit","rohit@g.com","gold")
user2.display()
        


    
