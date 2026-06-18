from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display_info(self):
        """Phương thức thường: Có thể được ghi đè ở lớp con để tùy biến hiển thị"""
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name}", end=" ")

    @abstractmethod
    def calculate_salary(self):
        """Phương thức trừu tượng: Bắt buộc các lớp con phải triển khai"""
        pass


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def display_info(self):
        super().display_info()
        print("| Loại: Full-time")

    def calculate_salary(self):
        return self.base_salary + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def display_info(self):
        super().display_info()
        print("| Loại: Part-time")

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate


class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def display_info(self):
        super().display_info()
        print("| Loại: Intern")

    def calculate_salary(self):
        return self.allowance



def display_employees(employees):
    print("\n--- DANH SÁCH NHÂN VIÊN ---")
    for employee in employees:
        employee.display_info()
    print()


def display_salaries(employees):
    print("\n--- BẢNG LƯƠNG NHÂN VIÊN ---")
    for employee in employees:
        
        salary = employee.calculate_salary()
        
        print(f"{employee.employee_id} | {employee.name:<12} | Lương: {salary:,.0f} VND")
    print()



def main():
   
    employees = [
        FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
        PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
        InternEmployee("E003", "Le Van C", 3000000)
    ]

   
    while True:
        print("=== EMPLOYEE SALARY MANAGER ===")
        print("1. Xem danh sách nhân viên")
        print("2. Tính lương toàn bộ nhân viên")
        print("3. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-3): ")

        if choice == '1':
            display_employees(employees)
        elif choice == '2':
            display_salaries(employees)
        elif choice == '3':
            print("Cảm ơn bạn đã sử dụng Employee Salary Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.\n")

if __name__ == "__main__":
    main()