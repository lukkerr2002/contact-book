from storage import Storage
from contacts import Contact, ContactBook

stor = Storage()
contact_book = ContactBook()

def main():
    saved_contacts = stor.load()
    for contact in saved_contacts:
        contact_book.add(contact)
        
    while True:
        user_input = input("""--- Contact Book ---
1. Add Contact
2. Search Contacts
3. List All Contacts
4. Delete Contact
5. Quit

Choose an option:""")
        
        if user_input == "1":
            name = input("Enter Contact's Name: ")
            phone = input("Enter Contact's Phone Number: ")
            email = input("Enter Contact's Email: ")
            
            contact = Contact(name, phone, email)
            contact_book.add(contact)
            stor.save(contact_book.contact_list)
            
        elif user_input == "2":
            term = input("Enter either the Contact's Name, Phone Number, or Email: ")
            results = contact_book.search(term)
            for contact in results:
                print(f"  {contact.name} | {contact.phone} | {contact.email}")
            if not results:
                print("No contacts found.")
            
        elif user_input == "3":
            contacts = contact_book.list_all()
            for contact in contacts:
                print(f"  {contact.name} | {contact.phone} | {contact.email}")
            if not contacts:
                print("No contacts yet.")
                    
        elif user_input == "4":
            name = input("Enter either the Contact's Name: ")
            contact_book.delete(name)
            stor.save(contact_book.contact_list)
            
        elif user_input == "5":
            return False

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
        exit(1)