from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name
    def display_info(self):
        print(f"{self.employee_id} | {self.name} | {self.get_type()}")
    @abstractmethod
    def calculate_salary(self):
        pass
    @abstractmethod
    def get_type(self):
        pass

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus
    def calculate_salary(self):
        return self.base_salary + self.bonus
    def get_type(self):
        return "Full-time"


class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate
    def calculate_salary(self):
        return self.working_hours * self.hourly_rate
    def get_type(self):
        return "Part-time"
class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance
    def calculate_salary(self):
        return self.allowance
    def get_type(self):
        return "Intern"

employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]

while True:
    print("""
            1. Danh sách nhân viên
            2. Bảng lương
            3. Thoát
""")

    match input("Nhập lựa chọn của bạn: "):
        case "1":
            for e in employees:
                e.display_info()
        case "2":
            for e in employees:
                print(f"{e.employee_id} | {e.name} | {e.calculate_salary()} VND")
        case "3":
            print("Thoát chương trình hẹn gặp lại ")
            break
        case _:
            print("Lựa chọn ko hợp lệ")