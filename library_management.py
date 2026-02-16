# library_management.py

import os

FILE_NAME = "books.txt"

# --- Utility Functions --- #

def load_books():
    """Load books from file into a list of dictionaries"""
    books = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            for line in f:
                title, author, status = line.strip().split("|")
                books.append({"title": title, "author": author, "status": status})
    return books

def save_books(books):
    """Save list of books to file"""
    with open(FILE_NAME, "w") as f:
        for book in books:
            f.write(f"{book['title']}|{book['author']}|{book['status']}\n")

def display_books(books, status=None):
    """Display books filtered by status"""
    filtered = [b for b in books if b['status']==status] if status else books
    if not filtered:
        print("No books to display.")
        return
    for idx, book in enumerate(filtered, 1):
        print(f"{idx}. {book['title']} by {book['author']} - {book['status']}")

# --- Main Functions --- #

def add_book():
    books = load_books()
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()

    # Prevent duplicate titles
    if any(b['title'].lower() == title.lower() for b in books):
        print("Book already exists!")
        return

    books.append({"title": title, "author": author, "status": "available"})
    save_books(books)
    print(f"Book '{title}' added successfully!")

def borrow_book():
    books = load_books()
    display_books(books, "available")
    title = input("Enter the title of the book to borrow: ").strip()
    
    for book in books:
        if book['title'].lower() == title.lower() and book['status']=="available":
            book['status'] = "borrowed"
            save_books(books)
            print(f"You have borrowed '{book['title']}'")
            return
    print("Book not available or does not exist.")

def return_book():
    books = load_books()
    display_books(books, "borrowed")
    title = input("Enter the title of the book to return: ").strip()
    
    for book in books:
        if book['title'].lower() == title.lower() and book['status']=="borrowed":
            book['status'] = "available"
            save_books(books)
            print(f"You have returned '{book['title']}'")
            return
    print("Book not found in borrowed list.")

def main():
    while True:
        print("\n--- Library Menu ---")
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Display Available Books")
        print("5. Display Borrowed Books")
        print("6. Exit")
        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            borrow_book()
        elif choice == "3":
            return_book()
        elif choice == "4":
            books = load_books()
            print("\nAvailable Books:")
            display_books(books, "available")
        elif choice == "5":
            books = load_books()
            print("\nBorrowed Books:")
            display_books(books, "borrowed")
        elif choice == "6":
            print("Exiting library system. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
