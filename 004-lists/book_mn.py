# Initialize an empty list to store books
books = []

# Function to add a new book
def add_book():
    print("\n--- Add a New Book ---")
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    isbn = input("Enter ISBN: ").strip()

    if not title or not author or not isbn:
        print("All fields are required!")
        return

    # Check for duplicate ISBN
    for book in books:
        if book['isbn'] == isbn:
            print("A book with this ISBN already exists!")
            return

    book = {'title': title, 'author': author, 'isbn': isbn}
    books.append(book)
    print(f"Book '{title}' added successfully!")

# Function to display all books
def display_books():
    print("\n--- All Books ---")
    if not books:
        print("No books in the library.")
    else:
        for i, book in enumerate(books, 1):
            print(f"{i}. Title: {book['title']}, Author: {book['author']}, ISBN: {book['isbn']}")

# Function to search for a book
def search_book():
    print("\n--- Search Book ---")
    search_term = input("Enter title or author to search: ").strip().lower()
    found_books = []

    for book in books:
        if search_term in book['title'].lower() or search_term in book['author'].lower():
            found_books.append(book)

    if found_books:
        print(f"Found {len(found_books)} book(s):")
        for book in found_books:
            print(f" - Title: {book['title']}, Author: {book['author']}, ISBN: {book['isbn']}")
    else:
        print("No books found matching your search.")

# Function to update a book
def update_book():
    print("\n--- Update Book ---")
    isbn = input("Enter the ISBN of the book to update: ").strip()
    for book in books:
        if book['isbn'] == isbn:
            print(f"Found: {book['title']} by {book['author']}")
            new_title = input("Enter new title (or press Enter to keep current): ").strip()
            new_author = input("Enter new author (or press Enter to keep current): ").strip()

            if new_title:
                book['title'] = new_title
            if new_author:
                book['author'] = new_author

            print("Book updated successfully!")
            return
    print("Book not found with that ISBN.")

# Function to delete a book
def delete_book():
    print("\n--- Delete Book ---")
    isbn = input("Enter the ISBN of the book to delete: ").strip()
    for book in books:
        if book['isbn'] == isbn:
            books.remove(book)
            print(f"Book '{book['title']}' deleted successfully!")
            return
    print("Book not found with that ISBN.")

# Main menu
def main():
    while True:
        print("\n" + "="*40)
        print("📚 Book Management System")
        print("="*40)
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. Exit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == '1':
            add_book()
        elif choice == '2':
            display_books()
        elif choice == '3':
            search_book()
        elif choice == '4':
            update_book()
        elif choice == '5':
            delete_book()
        elif choice == '6':
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please select a valid option.")

# Run the program
if __name__ == "__main__":
    main()