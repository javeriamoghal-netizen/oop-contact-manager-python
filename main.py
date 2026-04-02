import os

class ContactManager:

    def __init__(self):
        self.filename="contacts.txt"
        self.contacts={}
        self.load_contacts()

    def load_contacts(self):
        if os.path.exists(self.filename):
            with open(self.filename,"r")as file:
                for line in file:
                    name,phone=line.strip().split(",")
                    self.contacts[name]=phone
                
    def save_contacts(self):
        with open(self.filename,"w")as file:
            for name in self.contacts:
                file.write(name +","+self.contacts[name]+"\n")

    def add_contacts(self):
        name=input("Enter name:")
        phone=input("Enter phone number")
        self.contacts[name]=phone
        print("Contact added sucessfully!")

    def view_contacts(self):
        if not self.contacts:
            print("No contacts found.")
        else:
            for name in self.contacts:
                print(name,":",self.contacts[name])

    def search_contact(self):
        name=input("Enter name to search:")
        if name in self.contacts:
            print("Phone:",self.contacts[name])
        else:
            print("Contact not found.")

    def delete_contact(self):
        name=input("Enter name to delete:")
        if name in self.contacts:
            del self.contacts[name]
            self.save_contacts()
            print("Contact deleted.")
        else:
            print("Contact not found.")

manager=ContactManager()

while True:
    print("\n----OOP CONTACT MANAGER----")
    print("1.Add")
    print("2.View")
    print("3.Search")
    print("4.Delete")
    print("5.Exit")

    choice=input("Enter choice:")

    if choice=="1":
        manager.add_contacts()
    elif choice=="2":
        manager.view_contacts()
    elif choice=="3":
        manager.search_contact()
    elif choice=="4":
        manager.delete_contact()
    elif choice=="5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")




        


        

    

        
