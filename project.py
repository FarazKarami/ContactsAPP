import os
import time
from dataclasses import dataclass


# data model
@dataclass
class Contact:
    first_name: str
    last_name: str
    phone_number: str


class ContactBook:
    def __init__(self):
        self.contacts: list[Contact] = []

    # core operations

    def add_contact(self, first, last, phone):
        self.contacts.append(Contact(first, last, phone))

    def edit_contact(self, index, first, last, phone):
        if index < 0 or index >= len(self.contacts):
            raise IndexError("Invalid contact index!")
        self.contacts[index] = Contact(first, last, phone)

    def delete_contact(self, index):
        if index < 0 or index >= len(self.contacts):
            raise IndexError("Invalid contact index!")
        self.contacts.pop(index)

    def search_by_name(self, first, last):
        first = first.strip().lower()
        last = last.strip().lower()
        return [
            c
            for c in self.contacts
            if c.first_name.lower() == first and c.last_name.lower() == last
        ]

    def search_by_number(self, phone):
        return [c for c in self.contacts if c.phone_number == phone]

    def all_contacts(self):
        return self.contacts


# UI helpers (waits a seconds when the users choose an option)


def clear_screen():
    os.system("clear" if os.name != "nt" else "cls")


def pause(seconds=1):
    time.sleep(seconds)


# helper functions (stops the user to enter digits in name and alphabetical characters in phone number)
def validate_name(name: str) -> str:
    if not name.isalpha():
        raise ValueError("Name must contain only letters!")
    return name.title()


def validate_phone(phone: str) -> str:
    if not phone:
        raise ValueError("Phone number cannot be empty!")
    phone_digits = phone.replace(" ", "")
    if not phone_digits.isdigit():
        raise ValueError("Phone number must contain only digits!")
    return phone_digits


# menu


def main():
    book = ContactBook()

    while True:
        clear_screen()
        print("1. Add contact")
        print("2. Edit contact")
        print("3. Delete contact")
        print("4. Search by name")
        print("5. Search by number")
        print("6. Show all contacts")
        print("7. Exit")

        choice = input("Choose one of these numbers: ")

        if choice == "1":
            try:
                first = validate_name(input("First name: "))
                last = validate_name(input("Last name: "))
                phone = validate_phone(input("Phone: "))
                book.add_contact(first, last, phone)
                print("Contact added!")
            except ValueError as e:
                print(e)
            pause()

        elif choice == "2":
            for i, c in enumerate(book.contacts, start=1):
                print(f"{i} - {c.first_name} {c.last_name} | {c.phone_number}")
            idx = int(input("Index to edit: ")) - 1
            try:
                first = validate_name(input("New first name: "))
                last = validate_name(input("New last name: "))
                phone = validate_phone(input("New phone: "))
                book.edit_contact(idx, first, last, phone)
                print("Contact edited!")
            except (ValueError, IndexError) as e:
                print(e)
            pause()
        elif choice == "3":
            for i, c in enumerate(book.contacts, start=1):
                print(f"{i} - {c.first_name} {c.last_name} | {c.phone_number}")
            idx = int(input("Index to delete: ")) - 1
            book.delete_contact(idx)
            print("Contact deleted!")
            pause()

        elif choice == "4":
            first = input("First name: ")
            last = input("Last name: ")
            results = book.search_by_name(first, last)
            if not results:
                print("No contacts found!")
            else:
                for c in results:
                    print(f"{c.first_name} {c.last_name} | {c.phone_number}")
            input("Please press Enter to continue.")

        elif choice == "5":
            phone = input("Phone: ")
            results = book.search_by_number(phone)
            if not results:
                print("No contacts found!")
            else:
                for c in results:
                    print(f"{c.first_name} {c.last_name} | {c.phone_number}")
            input("Please press Enter to continue.")

        elif choice == "6":
            if not book.contacts:
                print("No contacts yet.")
            else:
                for i, c in enumerate(book.contacts, start=1):
                    print(f"{i} - {c.first_name} {c.last_name} | {c.phone_number}")
            input("Please press Enter to continue.")

        elif choice == "7":
            print("Exiting the app")
            pause(1)
            break

        else:
            print("Invalid choice!")
            pause()


if __name__ == "__main__":
    main()
