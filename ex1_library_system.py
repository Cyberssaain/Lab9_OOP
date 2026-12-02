# ==========================================
# Activity 8 - Exercise 1: Library Book Management System
# Name: Gerald Angelo Q. Cabiles
# ID Number: TUPM-26-1094
# GitHub: Cyberssaain
# Instructor: Engr. Gilfred Allen M. Madrigal
# ==========================================

class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def status_label(self):
        return "available" if self.available else "borrowed"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author, available):
        book = Book(title, author, available)
        self.books.append(book)

    def display_books(self):
        print("\n--- Books in Library ---")
        if not self.books:
            print("No books recorded.")
            return
        for i, book in enumerate(self.books, start=1):
            print(f"{i}. {book.title} by {book.author} - Status: {book.status_label()}")

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.available:
                    print(f"Error: '{book.title}' is already borrowed.")
                    return
                book.available = False
                print(f"Confirmed: '{book.title}' has been borrowed.")
                return
        print(f"Error: '{title}' does not exist in the library.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.available:
                    print(f"Notice: '{book.title}' is already available.")
                    return
                book.available = True
                print(f"Confirmed: '{book.title}' has been returned.")
                return
        print(f"Error: '{title}' does not exist in the library.")


def get_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value < 0:
                print("Please enter 0 or a positive whole number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def get_book_title(prompt):
    while True:
        title = input(prompt).strip()
        if not title:
            print("Book title cannot be empty.")
            continue
        if title.isdigit():
            print("Book title must be a text string, not just numbers.")
            continue
        return title


def get_availability(prompt):
    while True:
        status = input(prompt).strip().lower()
        if status in ("available", "yes", "y", "a", "true", "1"):
            return True
        if status in ("borrowed", "no", "n", "b", "false", "0"):
            return False
        print("Invalid status. Enter 'available' or 'borrowed' (or 'yes'/'no').")


def main():
    library = Library()

    num_books = get_positive_int("Enter the number of books to add: ")

    for idx in range(1, num_books + 1):
        print(f"\nBook #{idx}:")
        title = get_book_title("  Title: ")
        author = input("  Author: ").strip()
        if not author:
            author = "Unknown Author"
        available = get_availability("  Status (available/borrowed): ")
        library.add_book(title, author, available)

    library.display_books()

    if library.books:
        borrow_title = input("\nEnter book title to borrow (or press Enter to skip): ").strip()
        if borrow_title:
            library.borrow_book(borrow_title)
            library.display_books()

        return_title = input("\nEnter book title to return (or press Enter to skip): ").strip()
        if return_title:
            library.return_book(return_title)
            library.display_books()


if __name__ == "__main__":
    main()