class Employee:
    def __init__(self, *args, **kwargs):
        self.name: str = args[0]
        self.salary: float = args[1]

    def display_employee(self) -> dict:
        return {
            "name": self.name,
            "salary": self.salary
        }

    def get_hike_details(self) -> dict:
        updated_salary = self.salary + (self.salary * 0.10)
        return {
            "name": self.name,
            "current_salary": self.salary,
            "updated_salary": updated_salary
        }


if __name__ == "__main__":
    employees: list = list()

    while True:
        print("$" * 40)
        print("1. Add Employee Details")
        print("2. Display All Employee Details")
        print("3. Display Salary Hike (10% Increase)")
        print("4. Exit")
        print("$" * 40)

        choice = int(input("Enter a choice: "))
        print("*" * 40)

        if choice == 1:
            name: str = input("Enter Employee Name: ")
            salary: float = float(input("Enter Employee Salary: "))

            emp = Employee(name, salary)
            employees.append(emp)

            print("\nEmployee added successfully!\n")

        elif choice == 2:
            if not employees:
                print("No employees found.\n")
                continue

            all_emps = [emp.display_employee() for emp in employees]

            for emp in all_emps:
                print("Employee Details:")
                print(f"@ Name: {emp['name']}")
                print(f"@ Salary: {emp['salary']}")
                print("-" * 40)

        elif choice == 3:
            if not employees:
                print("No employees found.\n")
                continue

            
            hike_list = [emp.get_hike_details() for emp in employees] # Using List Comprehension to generate updated salary list

            for data in hike_list:
                print("Employee Salary Hike Details:")
                print(f"@ Name: {data['name']}")
                print(f"@ Current Salary: {data['current_salary']}")
                print(f"@ Updated Salary (+10%): {data['updated_salary']}")
                print("-" * 40)

        elif choice == 4:
            break

        else:
            print("Invalid choice! Enter between 1 to 4.")
