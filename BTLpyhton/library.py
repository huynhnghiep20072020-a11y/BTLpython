from book import Book
from student import Student

class Library:
    """Lớp quản lý thư viện."""
    
    def __init__(self):
        self.books = []
        self.students = []

    # --- QUẢN LÝ SÁCH ---
    def add_book(self, book):
        self.books.append(book)
        print(">> Thêm sách thành công!")

    def view_books(self):
        if not self.books:
            print("Danh sách sách hiện đang trống.")
            return
        print("\n--- DANH SÁCH SÁCH ---")
        for book in self.books:
            book.show_info()

    def search_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def delete_book(self, book_id):
        book = self.search_book(book_id)
        if book:
            self.books.remove(book)
            print(">> Xóa sách thành công!")
        else:
            print(">> Lỗi: Book not found!")

    # --- QUẢN LÝ SINH VIÊN ---
    def add_student(self, student):
        self.students.append(student)
        print(">> Thêm sinh viên thành công!")

    def view_students(self):
        if not self.students:
            print("Danh sách sinh viên hiện đang trống.")
            return
        print("\n--- DANH SÁCH SINH VIÊN ---")
        for student in self.students:
            student.show_info()

    def search_student(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.search_student(student_id)
        if student:
            self.students.remove(student)
            print(">> Xóa sinh viên thành công!")
        else:
            print(">> Lỗi: Student not found!")

    # --- MƯỢN / TRẢ SÁCH ---
    def borrow_book(self, student_id, book_id):
        student = self.search_student(student_id)
        if not student:
            print(">> Lỗi: Student not found!")
            return

        book = self.search_book(book_id)
        if not book:
            print(">> Lỗi: Book not found!")
            return

        if book.quantity > 0:
            book.quantity -= 1
            print(f">> Mượn thành công! Sinh viên {student.name} đã mượn '{book.title}'.")
        else:
            print(">> Lỗi: Sách này hiện đã hết trong kho!")

    def return_book(self, book_id):
        book = self.search_book(book_id)
        if not book:
            print(">> Lỗi: Book not found!")
            return
            
        book.quantity += 1
        print(f">> Trả sách '{book.title}' thành công!")