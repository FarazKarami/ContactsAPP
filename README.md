Contacts app

Video Demo: https://youtu.be/heVS4-UZaEE

Description:

    A simple Contact application written in Python. This project allows users to manage contacts directly from the terminal by adding, editing, deleting, searching, and listing contacts.

    The code is designed with clean structure, input validation, and separation of concerns, making it suitable for learning Python basics and object-oriented programming.

⸻

Features
	•	Add new contacts
	•	Edit existing contacts
	•	Delete contacts
	•	Search contacts by name
	•	Search contacts by phone number
	•	Display all contacts
	•	Input validation for names and phone numbers
	•	Clear terminal interface

⸻


How It Works

Data Model

The Contact class uses Python’s @dataclass to represent a contact:
	•   First name
	•	Last name
	•	Phone number

This makes the code cleaner and easier to maintain.

⸻

ContactBook Class

The ContactBook class manages all contact-related operations:
	•	Storing contacts in a list
	•	Adding, editing, and deleting contacts
	•	Searching by name or phone number

All business logic is handled here, separate from the user interface.

⸻

Input Validation

Helper functions ensure correct input:
	•	Names must contain only letters
	•	Phone numbers must contain only digits
	•	Invalid input raises clear error messages

⸻

User Interface

The program runs in a loop displaying a menu and responding to user choices. The terminal screen is cleared between actions for better readability.

⸻

Unit Testing

This project incorporates a comprehensive set of unit tests implemented using the pytest framework to verify the correctness, robustness, and reliability of the Contact Book application.

⸻

Testing Framework
	•	pytest
A modern Python testing framework used to create concise, readable, and maintainable test cases.
The test suite makes use of fixtures, assertions, and exception handling mechanisms provided by pytest.

⸻

Scope of Test Coverage

The unit tests cover the following functional components of the system:

Core ContactBook Operations
	•	Adding contacts
Verifies that new contacts are successfully appended to the contact list.
	•	Editing contacts
Ensures that existing contacts can be modified correctly and that invalid indices result in an IndexError.
	•	Deleting contacts
Confirms proper removal of contacts and validates error handling for invalid indices.

⸻

Search Functionality
	•	Search by name
Validates that name-based searches are case-insensitive and return accurate results.
	•	Search by phone number
Ensures correct retrieval of contacts using phone numbers.

⸻

Input Validation
	•	Name validation
Confirms that valid alphabetic names are accepted and that names containing non-alphabetic characters raise a ValueError.
	•	Phone number validation
Verifies acceptance of numeric phone numbers (with or without spaces) and rejection of invalid inputs containing non-numeric characters.

⸻

Expected Outcome

All test cases are expected to pass successfully, indicating that:
	•	The core functionalities of the Contact Book operate as intended
	•	Input validation rules are correctly enforced
	•	Error handling mechanisms function appropriately
