class Employee:
    def __init__(self, emp_id, name, department, skills=None):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.skills = skills if skills else []


class EmployeeSkillMatrix:
    def __init__(self):
        self.employees = {}  # emp_id -> Employee
        self.department_needs = {}  # department -> required skills

    # CRUD OPERATIONS -----------------------
    def create_employee(self, emp_id, name, department, skills):
        if emp_id in self.employees:
            print("❌ Employee ID already exists!")
            return
        self.employees[emp_id] = Employee(emp_id, name, department, skills)
        print(f"✅ Employee {name} added.")

    def read_employee(self, emp_id):
        return self.employees.get(emp_id, "❌ Employee not found.")

    def update_employee(self, emp_id, name=None, department=None, skills=None):
        if emp_id not in self.employees:
            print("❌ Employee not found.")
            return
        emp = self.employees[emp_id]
        if name: emp.name = name
        if department: emp.department = department
        if skills: emp.skills = skills
        print(f"✅ Employee {emp_id} updated.")

    def delete_employee(self, emp_id):
        if emp_id in self.employees:
            del self.employees[emp_id]
            print(f"✅ Employee {emp_id} deleted.")
        else:
            print("❌ Employee not found.")

    # SHOW ALL EMPLOYEES -----------------------
    def show_all_employees(self):
        if not self.employees:
            print("⚠️ No employees found.")
            return

        print("\n===== Employee List =====")
        print(f"{'ID':<5} {'Name':<15} {'Department':<15} {'Skills'}")
        print("-" * 60)
        for emp in self.employees.values():
            skills_str = ", ".join(emp.skills)
            print(f"{emp.emp_id:<5} {emp.name:<15} {emp.department:<15} {skills_str}")

    # FIND EXPERTS -----------------------
    def find_experts(self, skill):
        experts = [emp for emp in self.employees.values() if skill in emp.skills]
        return experts if experts else f"No experts found for {skill}"

    # SKILL GAP REPORT -----------------------
    def set_department_needs(self, department, required_skills):
        self.department_needs[department] = required_skills
        print(f"✅ Department needs set for {department}.")

    def generate_skill_gap_report(self, department):
        if department not in self.department_needs:
            return f"❌ No required skills set for {department} department."

        required_skills = set(self.department_needs[department])
        dept_employees = [emp for emp in self.employees.values() if emp.department == department]

        if not dept_employees:
            return f"⚠️ No employees in {department} department."

        all_emp_skills = set(skill for emp in dept_employees for skill in emp.skills)
        missing_skills = required_skills - all_emp_skills

        # Print as table
        print(f"\n===== Skill Gap Report: {department} Department =====")
        print(f"{'Required Skills':<30} {'Current Skills':<30} {'Missing Skills'}")
        print("-" * 90)
        print(f"{', '.join(required_skills):<30} {', '.join(all_emp_skills):<30} {', '.join(missing_skills) if missing_skills else 'None'}")


# ---------------- MENU-DRIVEN APP ----------------
def main():
    matrix = EmployeeSkillMatrix()

    # Preloading sample employees
    matrix.create_employee(1, "Alice", "IT", ["Python", "SQL"])
    matrix.create_employee(2, "Bob", "IT", ["Java", "Cloud"])
    matrix.create_employee(3, "Charlie", "HR", ["Recruitment", "Communication"])

    # Preloading department needs
    matrix.set_department_needs("IT", ["Python", "SQL", "Cloud", "Cybersecurity"])
    matrix.set_department_needs("HR", ["Recruitment", "Training", "Communication"])

    while True:
        print("\n===== Employee Skill Matrix Menu =====")
        print("1. Add Employee")
        print("2. View Employee")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Find Experts")
        print("6. Set Department Needs")
        print("7. Generate Skill Gap Report")
        print("8. Show All Employees")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            skills = input("Enter Skills (comma separated): ").split(",")
            skills = [s.strip() for s in skills]
            matrix.create_employee(emp_id, name, department, skills)

        elif choice == "2":
            emp_id = int(input("Enter Employee ID: "))
            print(matrix.read_employee(emp_id))

        elif choice == "3":
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter new Name (or leave blank): ")
            department = input("Enter new Department (or leave blank): ")
            skills_input = input("Enter new Skills (comma separated, or leave blank): ")
            skills = [s.strip() for s in skills_input.split(",")] if skills_input else None
            matrix.update_employee(emp_id, name if name else None, department if department else None, skills)

        elif choice == "4":
            emp_id = int(input("Enter Employee ID: "))
            matrix.delete_employee(emp_id)

        elif choice == "5":
            skill = input("Enter Skill to search: ")
            experts = matrix.find_experts(skill)
            if isinstance(experts, str):
                print(experts)
            else:
                print("\nExperts in", skill)
                print(f"{'ID':<5} {'Name':<15} {'Department':<15} {'Skills'}")
                print("-" * 60)
                for emp in experts:
                    print(f"{emp.emp_id:<5} {emp.name:<15} {emp.department:<15} {', '.join(emp.skills)}")

        elif choice == "6":
            dept = input("Enter Department: ")
            skills = input("Enter Required Skills (comma separated): ").split(",")
            skills = [s.strip() for s in skills]
            matrix.set_department_needs(dept, skills)

        elif choice == "7":
            dept = input("Enter Department: ")
            print(matrix.generate_skill_gap_report(dept))

        elif choice == "8":
            matrix.show_all_employees()

        elif choice == "9":
            print("Exiting... ✅")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
