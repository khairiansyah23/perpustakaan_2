class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"Buku '{self.title}' berhasil dipinjam.")
        else:
            print(f"Buku '{self.title}' sedang dipinjam.")

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(f"Buku '{self.title}' berhasil dikembalikan.")
        else:
            print(f"Buku '{self.title}' tidak sedang dipinjam.")


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []


class Staff:
    def __init__(self, name, staff_id):
        self.name = name
        self.staff_id = staff_id


class BorrowTransaction:
    def __init__(self, book, member, staff):
        self.book = book
        self.member = member
        self.staff = staff
        self.borrow_date = None
        self.returned = False

    def borrow_book(self, borrow_date):
        if not self.book.is_borrowed:
            self.book.borrow()
            self.borrow_date = borrow_date
            self.member.borrowed_books.append(self)
            self.returned = False
            print(f"Transaksi peminjaman dicatat pada {borrow_date}")
        else:
            print("Transaksi gagal, buku sedang dipinjam.")

    def return_book(self):
        if not self.returned:
            self.book.return_book()
            self.returned = True
            print("Transaksi pengembalian selesai.")
        else:
            print("Buku sudah dikembalikan.")


book1 = Book("Filsofi Kopi", "Dewi Lestari", "1023")
member1 = Member("khairi", "MUIN1027")
staff1 = Staff("jarwo", "SUIN001")

transaksi1 = BorrowTransaction(book1, member1, staff1)

transaksi1.borrow_book("26 Februari 2026")

transaksi1.return_book()