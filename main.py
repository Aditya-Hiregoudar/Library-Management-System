import csv
import os

DATA_FILE = 'library_data.csv'

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'name', 'author', 'status', 'issuer'])

def load_data():
    library = []
    with open(DATA_FILE, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            library.append(row)
    return library

def save_data(library):
    with open(DATA_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'name', 'author', 'status', 'issuer'])
        writer.writeheader()
        for book in library:
            writer.writerow(book)

def add_book():
    library = load_data()
    book_id = input("Enter Book ID: ")
    for book in library:
        if book['id'] == book_id:
            print("Book ID already exists!\n")
            return
    book_name = input("Enter Book Name: ")
    author_name = input("Enter Author Name: ")
    library.append({'id': book_id, 'name': book_name, 'author': author_name, 'status': 'Available', 'issuer': 'N/A'})
    save_data(library)
    print("Book added successfully!\n")

def issue_book():
    library = load_data()
    book_id = input("Enter Book ID to issue: ")
    for book in library:
        if book['id'] == book_id:
            if book['status'] == 'Available':
                book['status'] = 'Issued'
                book['issuer'] = input("Enter Issuer Name: ")
                save_data(library)
                print(f"Book '{book['name']}' issued to {book['issuer']}.\n")
            else:
                print("Book is already issued!\n")
            return
    print("Book ID not found!\n")

def return_book():
    library = load_data()
    book_id = input("Enter Book ID to return: ")
    for book in library:
        if book['id'] == book_id:
            if book['status'] == 'Issued':
                book['status'] = 'Available'
                book['issuer'] = 'N/A'
                save_data(library)
                print(f"Book '{book['name']}' returned successfully.\n")
            else:
                print("Book is already available!\n")
            return
    print("Book ID not found!\n")

def display_books():
    library = load_data()
    if not library:
        print("Library is empty!\n")
        return
    print(f"{'ID':<10}{'Name':<30}{'Author':<20}{'Status':<10}{'Issuer':<20}")
    print("-"*90)
    for book in library:
        print(f"{book['id']:<10}{book['name']:<30}{book['author']:<20}{book['status']:<10}{book['issuer']:<20}")
    print()

def main():
    while True:
        print("Library Management System")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Display Books")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_book()
        elif choice == '2':
            issue_book()
        elif choice == '3':
            return_book()
        elif choice == '4':
            display_books()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
