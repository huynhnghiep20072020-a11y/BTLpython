from abc import ABC, abstractmethod

class Displayable(ABC):
    """Lớp trừu tượng định nghĩa phương thức hiển thị chung."""
    @abstractmethod
    def show_info(self):
        pass

class Book(Displayable):
    """Lớp đại diện cho Sách, kế thừa Displayable."""
    
    def __init__(self, book_id, title, author, quantity):
        self.id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity  # Kích hoạt setter ngay lúc khởi tạo

    @property
    def quantity(self):
        """Getter đọc số lượng sách."""
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        """Setter kiểm duyệt số lượng sách không được âm (Encapsulation)."""
        if value < 0:
            raise ValueError("Số lượng không được âm!")
        self.__quantity = value

    def show_info(self):
        """Đa hình (Polymorphism): Hiển thị thông tin theo cấu trúc của Sách."""
        print(f"{self.id} | {self.title} | {self.author} | {self.quantity}")