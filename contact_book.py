import json
import os

# This is the file where all contacts will be saved permanently
CONTACTS_FILE = "contacts.json"


def load_contacts():
    """Loads contacts from the JSON file. Returns empty dict if file doesn't exist or is empty."""
    try:
        with open(CONTACTS_FILE, "r") as file:
            content = file.read().strip()
            if content:
                return json.loads(content)
            return {}
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("Warning: contacts file was corrupted. Starting fresh.")
        return {}
    except PermissionError:
        print("Error: No permission to read contacts file.")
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
    print("6. Export Contacts")
    print("7. Exit")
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
    
    while True:
        phone = input("Enter phone number (10 digits): ").strip()
        if phone.isdigit() and len(phone) == 10:
            break
        else:
            print("Invalid Phone Number. Please enter exactly 10 digits")
    
    while True:
          email = input("Enter email: ").strip().lower()
          if "@" in email and "." in email:
              break
          else:
              print("Invalid Email. Please enter valid email.")
    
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
    print(f"Total Contacts: {len(contacts)}")
    
    # Check if there are any contacts
    if not contacts:
        print("No contacts found.")
        return
    
    # Loop through every contact and print details
    for name in sorted(contacts):
        details = contacts[name]
        print(f"\nName  : {name}")
        print(f"Phone : {details['phone']}")
        print(f"Email : {details['email']}")
        print("-" * 30)     

def search_contact(contacts):
    """Searches for contacts by partial name match."""
    print("\n--- Search Contact ---")
    
    # Get search query from user
    query = input("Enter name to search: ").strip().lower()
    
    # Find all contacts where query matches part of the name
    results = []
    for name in contacts:
        if query in name.lower():
            results.append(name)
    
    # Show results
    if results:
        print(f"\n{len(results)} contact(s) found:")
        for name in results:
            print(f"\nName  : {name}")
            print(f"Phone : {contacts[name]['phone']}")
            print(f"Email : {contacts[name]['email']}")
            print("-" * 30)
    else:
        print(f"No contacts found matching '{query}'.")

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
    
    # Ask for confirmation before saving
    confirm = input("\nSave changes? (yes/no): ").strip().lower()

    if confirm == "yes":
        save_contacts(contacts)
        print(f"Contact '{name}' updated successfully.")
    else:
        print("Update cancelled. No changes saved.")  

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

def export_contacts(contacts):
    """Exports all contacts to a backup JSON file."""
    print("\n--- Export Contacts ---")
    
    # Check if there are any contacts to export
    if not contacts:
        print("No contacts to export.")
        return
    
    # Write all contacts to backup file
    with open("contacts_backup.json", "w") as file:
        json.dump(contacts, file, indent=4)
    
    print(f"Successfully exported {len(contacts)} contact(s) to contacts_backup.json")                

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
            export_contacts(contacts)
        elif choice == "7":
            print("Goodbye")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")    


# This line means — only run main() if this file is run directly
# If someone imports this file, main() won't run automatically
if __name__ == "__main__":
    main()    