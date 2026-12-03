
import json
import os

FILE_NAME = "contacts.json"


# Function 1: Load contacts
def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

            if isinstance(contacts, list):
                return contacts

            return []

    except (FileNotFoundError, json.JSONDecodeError):
        return []


# Function 2: Save contacts
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Function 3: Add a contact
def add_contact(contacts):
    print("\n--- Add Contact ---")

    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone:
        print("Name and phone number are required!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact added successfully!")


# Function 4: List all contacts
def list_contacts(contacts):
    print("\n--- Contact List ---")

    if not contacts:
        print("No contacts found.")
        return

    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


# Function 5: Search a contact
def search_contact(contacts):
    print("\n--- Search Contact ---")

    search_name = input("Enter name to search: ").strip().lower()

    found = False

    for contact in contacts:
        if search_name in contact["name"].lower():
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("Contact not found.")


# Function 6: Edit a contact
def edit_contact(contacts):
    print("\n--- Edit Contact ---")

    search_name = input("Enter name to edit: ").strip().lower()

    matches = [
        contact for contact in contacts
        if search_name in contact["name"].lower()
    ]

    if not matches:
        print("Contact not found.")
        return

    for i, contact in enumerate(matches, start=1):
        print(i, "-", contact["name"])

    try:
        choice = int(input("Select contact number: "))

        if 1 <= choice <= len(matches):
            contact = matches[choice - 1]

            name = input("Enter new name: ").strip()
            phone = input("Enter new phone: ").strip()
            email = input("Enter new email: ").strip()

            if name:
                contact["name"] = name
            if phone:
                contact["phone"] = phone
            if email:
                contact["email"] = email

            save_contacts(contacts)
            print("Contact updated successfully!")

        else:
            print("Invalid contact number.")

    except ValueError:
        print("Please enter a valid number.")


# Function 7: Delete a contact
def delete_contact(contacts):
    print("\n--- Delete Contact ---")

    search_name = input("Enter name to delete: ").strip().lower()

    matches = [
        contact for contact in contacts
        if search_name in contact["name"].lower()
    ]

    if not matches:
        print("Contact not found.")
        return

    for i, contact in enumerate(matches, start=1):
        print(i, "-", contact["name"])

    try:
        choice = int(input("Select contact number: "))

        if 1 <= choice <= len(matches):
            contact = matches[choice - 1]

            contacts.remove(contact)
            save_contacts(contacts)

            print("Contact deleted successfully!")

        else:
            print("Invalid contact number.")

    except ValueError:
        print("Please enter a valid number.")


# Main Function
def main():

    contacts = load_contacts()

    while True:

        print("\n================================")
        print("         CONTACT BOOK")
        print("================================")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            list_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            edit_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please try again.")


# Start the program
if __name__ == "__main__":
    main()
