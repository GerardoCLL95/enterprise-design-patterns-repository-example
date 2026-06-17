class Book:
    def __init__(self, book_id, title):
        self.book_id = book_id
        self.title = title


class BookRepository:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def get_by_id(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None


def main():
    repository = BookRepository()

    repository.add(Book(1, "Clean Code"))
    repository.add(Book(2, "Design Patterns"))
    repository.add(Book(3, "Refactoring"))

    book = repository.get_by_id(2)

    if book:
        print(f"Book Found: {book.title}")
    else:
        print("Book not found")


if __name__ == "__main__":
    main()