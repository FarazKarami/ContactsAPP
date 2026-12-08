import pytest
from project import ContactBook, validate_name, validate_phone


@pytest.fixture
def contact_book():
    book = ContactBook()
    book.add_contact("Faraz", "Karami", "9111111111")
    book.add_contact("Thierry", "Henry", "9111111112")
    return book


def test_add_contact(contact_book):
    contact_book.add_contact("Faraz", "Karami", "9111111111")
    assert len(contact_book.contacts) == 3


def test_edit_contact(contact_book):
    contact_book.edit_contact(0, "Thierry", "Henry", "9111111112")
    assert contact_book.contacts[0].last_name == "Henry"
    with pytest.raises(IndexError):
        contact_book.edit_contact(10, "A", "B", "C")


def test_delete_contact(contact_book):
    contact_book.delete_contact(1)
    assert len(contact_book.contacts) == 1
    with pytest.raises(IndexError):
        contact_book.delete_contact(10)


def test_search_by_name(contact_book):
    results = contact_book.search_by_name("faraz", "karami")
    assert len(results) == 1
    results = contact_book.search_by_name("FARAZ", "KARAMI")
    assert len(results) == 1


def test_search_by_number(contact_book):
    results = contact_book.search_by_number("9111111111")
    assert len(results) == 1


def test_validate_name():
    assert validate_name("faraz") == "Faraz"
    with pytest.raises(ValueError):
        validate_name("Faraz8")


def test_validate_phone():
    assert validate_phone("9111111111") == "9111111111"
    assert validate_phone("911 111 1111") == "9111111111"
    with pytest.raises(ValueError):
        validate_phone("91a11")
