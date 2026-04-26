books = {}


def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    if book_id in books:
        print("Book already exists!")
    else:
        books[book_id] = {"title": title, "author": author, "issued": False}
        print("Book added successfully!")


def view_books():
    if not books:
        print("No books available.")
        return

    print("\nBooks List:")
    for book_id, info in books.items():
        status = "Issued" if info["issued"] else "Available"
        print(f"ID: {book_id}, Title: {info['title']}, Author: {info['author']}, Status: {status}")


def issue_book():
    book_id = input("Enter Book ID to issue: ")

    if book_id in books:
        if books[book_id]["issued"]:
            print("Book already issued.")
        else:
            books[book_id]["issued"] = True
            print("Book issued successfully!")
    else:
        print("Book not found.")


def return_book():
    book_id = input("Enter Book ID to return: ")

    if book_id in books:
        if not books[book_id]["issued"]:
            print("Book was not issued.")
        else:
            books[book_id]["issued"] = False
            print("Book returned successfully!")
    else:
        print("Book not found.")


while True:
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_book()
    elif choice == '2':
        view_books()
    elif choice == '3':
        issue_book()
    elif choice == '4':
        return_book()
    elif choice == '5':
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")


