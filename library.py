"""Library Book Management System"""

import json
import os

DATA_FILE = "books.json"


def load_books():
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Warning: could not read data file. Starting with an empty library.")
        return {}


def save_books(books):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=4)


actions = {}

def add_book(books):
    book_id = input("Enter Book ID: ").strip()
    if not book_id:
        print("Book ID cannot be empty.")
        return
    if book_id in books:
        print(f"A book with ID '{book_id}' already exists.")
        return

    title = input("Enter title: ").strip()
    author = input("Enter author: ").strip()
    if not title or not author:
        print("Title and author cannot be empty.")
        return

    books[book_id] = {"title": title, "author": author, "available": True}
    save_books(books)
    print(f"Book '{title}' added successfully.")


actions["1"] = add_book





def print_table(books):
    print(f"{'ID':<10}{'Title':<30}{'Author':<25}{'Status':<10}")
    print("-" * 75)
    for bid, b in books.items():
        status = "Available" if b["available"] else "Issued"
        print(f"{bid:<10}{b['title']:<30}{b['author']:<25}{status:<10}")
    print()


def display_available_books(books):
    available = {bid: b for bid, b in books.items() if b["available"]}
    if not available:
        print("No books are currently available.")
        return
    print("\nAvailable books:")
    print_table(available)


actions["3"] = display_available_books





def search_book(books):
    query = input("Enter Book ID, title or author to search: ").strip().lower()
    if not query:
        print("Search term cannot be empty.")
        return

    results = {
        bid: b for bid, b in books.items()
        if query == bid.lower()
        or query in b["title"].lower()
        or query in b["author"].lower()
    }

    if not results:
        print("No matching books found.")
        return

    print(f"\nFound {len(results)} book(s):")
    print_table(results)


actions["2"] = search_book
# ===== FEATURES GO ABOVE THIS LINE =====


def show_menu():
    print("\n===== Library Book Management System =====")
    print("1. Add a book")
    print("2. Search for a book")
    print("3. Display available books")
    print("4. Update book availability")
    print("5. Exit")


def main():
    books = load_books()
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(books)
        else:
            print("Invalid choice or feature not available yet.")


if __name__ == "__main__":
    main()