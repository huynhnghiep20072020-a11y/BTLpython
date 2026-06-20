from abc import ABC, abstractmethod

class Person(ABC):
    """Lớp cha trừu tượng đại diện cho một người."""
    
    def __init__(self, person_id, name):
        self.id = person_id
        self.name = name

    @abstractmethod
    def show_info(self):
        """Phương thức trừu tượng ép buộc các lớp con phải ghi đè."""
        pass

class Student(Person):
    """Lớp Sinh viên kế thừa từ Person (Inheritance)."""
    
    def __init__(self, student_id, name, class_name):
        super().__init__(student_id, name)
        self.class_name = class_name

    def show_info(self):
        """Đa hình (Polymorphism): Hiển thị thông tin theo cấu trúc của Sinh viên."""
        print(f"Mã SV: {self.id} | Họ tên: {self.name} | Lớp: {self.class_name}")