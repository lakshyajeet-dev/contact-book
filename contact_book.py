import json
import os

# This is the file where all contacts will be saved permanently
CONTACTS_FILE = "contacts.json"


def load_contacts():
    """Loads contacts from the JSON file. Returns empty dict if file doesn't exist or is empty."""
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            content = file.read().strip()   # read the file content
            if content:                      # if file has something in it
                return json.loads(content)   # parse and return it
            return {}                        # if file is empty return empty dict
    return {}


def save_contacts(contacts):
    """Saves all contacts to the JSON file."""
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

def show_menu():
    """Displays the main menu options."""
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    print("========================")   

def add_contact(contacts):
    """Adds a new contact to the contacts dictionary and saves it."""
    print("\n--- Add New Contact ---")
    
    # Get contact details from user
    name = input("Enter name: ").strip().title()
    
    # Check if contact already exists
    if name in contacts:
        print(f"Contact '{name}' already exists.")
        return
    
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip().lower()
    
    # Store contact as a dictionary inside contacts
    contacts[name] = {
        "phone": phone,
        "email": email
    }
    
    # Save updated contacts to file
    save_contacts(contacts)
    print(f"Contact '{name}' added successfully.")   

def view_contacts(contacts):
    """Displays all saved contacts."""
    print("\n--- All Contacts ---")
    
    # Check if there are any contacts
    if not contacts:
        print("No contacts found.")
        return
    
    # Loop through every contact and print details
    for name, details in contacts.items():
        print(f"\nName  : {name}")
        print(f"Phone : {details['phone']}")
        print(f"Email : {details['email']}")
        print("-" * 30)     

def search_contact(contacts):
    """Searches for a contact by name."""
    print("\n--- Search Contact ---")
    
    # Get search name from user
    name = input("Enter name to search: ").strip().title()
    
    # Check if contact exists
    if name in contacts:
        print(f"\nContact found!")
        print(f"Name  : {name}")
        print(f"Phone : {contacts[name]['phone']}")
        print(f"Email : {contacts[name]['email']}")
    else:
        print(f"No contact found with name '{name}'.")

def update_contact(contacts):
    """Updates phone or email of an existing contact."""
    print("\n--- Update Contact ---")
    
    # Get name of contact to update
    name = input("Enter name of contact to update: ").strip().title()
    
    # Check if contact exists
    if name not in contacts:
        print(f"No contact found with name '{name}'.")
        return
    
    # Show current details
    print(f"\nCurrent details:")
    print(f"Phone : {contacts[name]['phone']}")
    print(f"Email : {contacts[name]['email']}")
    
    # Ask what to update
    print("\nWhat do you want to update?")
    print("1. Phone")
    print("2. Email")
    print("3. Both")
    update_choice = input("Enter choice (1-3): ").strip()
    
    if update_choice == "1":
        contacts[name]['phone'] = input("Enter new phone: ").strip()
    elif update_choice == "2":
        contacts[name]['email'] = input("Enter new email: ").strip().lower()
    elif update_choice == "3":
        contacts[name]['phone'] = input("Enter new phone: ").strip()
        contacts[name]['email'] = input("Enter new email: ").strip().lower()
    else:
        print("Invalid choice.")
        return
    
    # Save updated contacts
    save_contacts(contacts)
    print(f"Contact '{name}' updated successfully.")   

def delete_contact(contacts):
    """Deletes a contact from the contacts dictionary."""
    print("\n--- Delete Contact ---")
    
    # Get name of contact to delete
    name = input("Enter name of contact to delete: ").strip().title()
    
    # Check if contact exists
    if name not in contacts:
        print(f"No contact found with name '{name}'.")
        return
    
    # Show contact details before deleting
    print(f"\nContact found:")
    print(f"Name  : {name}")
    print(f"Phone : {contacts[name]['phone']}")
    print(f"Email : {contacts[name]['email']}")
    
    # Ask for confirmation before deleting
    confirm = input(f"\nAre you sure you want to delete '{name}'? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        del contacts[name]
        save_contacts(contacts)
        print(f"Contact '{name}' deleted successfully.")
    else:
        print("Delete cancelled.")         

def main():
    """Main function that runs the contact book app."""
    # Load existing contacts when app starts
    contacts = load_contacts()
    
    while True:
        # Show menu
        show_menu()
        
        # Ask user what they want to do
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)  
        elif choice == "3":
            search_contact(contacts)  
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
             delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# This line means — only run main() if this file is run directly
# If someone imports this file, main() won't run automatically
if __name__ == "__main__":
    main()    