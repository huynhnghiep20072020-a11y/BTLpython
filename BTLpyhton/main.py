from book import Book
from student import Student
from library import Library

def main():
    lib = Library()

    
    lib.add_book(Book("B01", "Nhập môn Lập trình Python", "Guido van Rossum", 5))
    lib.add_book(Book("B02", "Cấu trúc dữ liệu & Giải thuật", "Nguyễn Văn A", 0)) # Sách hết hàng
    lib.add_book(Book("B03", "Lập trình Hướng đối tượng", "Trần Văn B", 12))

    lib.add_student(Student("SV01", "Huỳnh Nhơn Nguyên Nghiệp", "CNTT5"))
    lib.add_student(Student("SV02", "Phạm Thị Lan", "CNTT2"))
    lib.add_student(Student("SV03", "Lê Minh Tuấn", "CNTT3"))
    
    print("\n[Hệ thống] Đã nạp dữ liệu mẫu thành công!")

    while True:
        print("\n========== LIBRARY MANAGEMENT ==========")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Add Student")
        print("6. View Students")
        print("7. Search Student")
        print("8. Delete Student")
        print("9. Borrow Book")
        print("10. Return Book")
        print("0. Exit")
        print("========================================")
        
        choice = input("Chọn chức năng (0-10): ").strip()

        match choice:
            case "1":
                book_id = input("Mã sách: ").strip()
                title = input("Tên sách: ").strip()
                author = input("Tác giả: ").strip()
                
                while True:
                    try:
                        quantity = int(input("Số lượng: "))
                        new_book = Book(book_id, title, author, quantity)
                        lib.add_book(new_book)
                        break
                    except ValueError as e:
                        if "invalid literal" in str(e).lower() or "base 10" in str(e).lower():
                            print(">> Lỗi: Nhập sai kiểu dữ liệu! Số lượng phải là số nguyên.")
                        else:
                            print(f">> Lỗi: {e}")

            case "2":
                lib.view_books()

            case "3":
                book_id = input("Nhập mã sách cần tìm: ").strip()
                book = lib.search_book(book_id)
                if book:
                    print(">> Đã tìm thấy sách:")
                    book.show_info()
                else:
                    print(">> Lỗi: Book not found!")

            case "4":
                book_id = input("Nhập mã sách cần xóa: ").strip()
                lib.delete_book(book_id)

            case "5":
                student_id = input("Mã sinh viên: ").strip()
                name = input("Họ tên: ").strip()
                class_name = input("Lớp: ").strip()
                new_student = Student(student_id, name, class_name)
                lib.add_student(new_student)

            case "6":
                lib.view_students()

            case "7":
                student_id = input("Nhập mã sinh viên cần tìm: ").strip()
                student = lib.search_student(student_id)
                if student:
                    print(">> Đã tìm thấy sinh viên:")
                    student.show_info()
                else:
                    print(">> Lỗi: Student not found!")

            case "8":
                student_id = input("Nhập mã sinh viên cần xóa: ").strip()
                lib.delete_student(student_id)

            case "9":
                student_id = input("Nhập mã sinh viên mượn sách: ").strip()
                book_id = input("Nhập mã sách cần mượn: ").strip()
                lib.borrow_book(student_id, book_id)

            case "10":
                book_id = input("Nhập mã sách muốn trả: ").strip()
                lib.return_book(book_id)

            case "0":
                print("Hệ thống đã thoát. Tạm biệt!")
                break

            case _:
                print(">> Lỗi: Lựa chọn không hợp lệ. Vui lòng nhập từ 0 đến 10.")

if __name__ == "__main__":
    main()