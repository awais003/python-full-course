# Contact Book App

contacts = {}

while True:
    print("\n========CONTACT BOOK========")
    print("1. Add new Contact")
    print("2. View Contacts")
    print("3. Search Contacts")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Choose an option:")

    if choice == "1":
        name = input("Enter contact name:")
        phone = input("Enter phone number:")
        contacts[name] = phone
        print("Contact added successfully")

    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts available")
        else:
            print("Saved Contacts")
            for name, phone in contacts.items():
                print(f"Name: {name} | Phone: {phone}")

    elif choice == "3":
        name = input("Enter name to search:")
        if name in contacts:
            print(f"Name: {name}")
            print(f"Phone: {contacts[name]}")
        else:
            print("Contact not found!")

    elif choice == "4":
        name = input("Enter name to delete contact")
        if name in contacts:
            contacts.pop(name)
            print("Contact deleted successfully")
        else:
            print("Contact not found")

    elif choice == "5":
        print("Thank you for using Contact Book App")
        break
    else:
        print("Invalid choice")