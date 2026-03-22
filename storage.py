import json
import contacts

class Storage:
    
    def __init__(self, filepath="contacts.json"):
        self.filepath = filepath
        
        
    def load(self):
        try: 
            with open(self.filepath, "r") as contact_file:
                data = json.load(contact_file)
                contact_list = []
                for contact in data:
                    contact_list.append(contacts.Contact.from_dict(contact))
                return contact_list
            
        except FileNotFoundError as e:
            print("No existing contacts found. Starting fresh.")
            return []
            
    def save(self, contact_list):
        with open(self.filepath, "w") as contact_file:
            data = []
            for contact in contact_list:
                data.append(contact.to_dict())
            json.dump(data, contact_file, indent=2)
        