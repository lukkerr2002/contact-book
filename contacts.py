# 


class Contact:
    
    def __init__(self, name, phone, email) -> None:
        self.name = name
        self.phone = phone
        self.email = email
    
    def to_dict(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["phone"], data["email"])
    
class ContactBook:
    
    def __init__(self) -> None:
        self.contact_list = []
    
    # Add A Contact
    def add(self, contact):
        self.contact_list.append(contact)
    
    # Delete A Contact
    def delete(self, name):
        for contact in self.contact_list:
            if contact.name == name:
                self.contact_list.remove(contact)
                return True
        return False
    
    # Three Ways To Search  
    def search(self, term):
        results = []
        for contact in self.contact_list:
            if (term.lower() in contact.name.lower() or
                term in contact.phone or
                term.lower() in contact.email.lower()):
                results.append(contact)
        return results
    
    # List All Contacts
    def list_all(self): 
        return self.contact_list
