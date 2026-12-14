import math

# Datele studentului: Lazăr George-Gabriel, echipa E11
PRENUME = "George-Gabriel"      # toate prenumele, cu cratima
NUME_FAMILIE = "Lazăr"          # numele de familie
X = len(PRENUME)                # 14 (13 litere + 1 cratima)
Y = len(NUME_FAMILIE)           # 5
# X % 6 == 2  ->  display_employee din Manager afiseaza doar departamentul

NR_MANAGERI = Y // 5            # Y/5 = 5/5 = 1 obiect Manager
NR_TASKURI = math.ceil(Y / 6)   # Y/6 = 0.83 -> rotunjit in sus = 1 task
DEPARTAMENT = "E11_Lazar_Grosu"       # numarul echipei + numele de familie


class Employee:
    """Common base class for all employees"""
    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}  # dict with task_name:status
        Employee.emp_count += 1

    def display_emp_count(self):
        "Displays the number of employees"
        print(f"Total number of employee(s) is {Employee.emp_count}")

    def display_employee(self):
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__(self):
        Employee.emp_count -= 1

    def update_salary(self, new_salary):
        self.salary = new_salary

## Typical status(es) for tasks in companies
##    New - just created
##    Pending / Asigned - manager asigned it to an employee
##    In progress - employee still working on it
##    Completed /Done - finished succesfully
##    Rejected - just created
##    Deprecated - no longer relevant
##    Blocked - hit a roadblock, can no longer work on it

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks.keys():
            if self.tasks[name] == status:
                print(name)


class Manager(Employee):
    """Clasa Manager mosteneste clasa Employee"""
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.position = position
        self.department = department
        for task_name in task:
            self.modify_task(task_name)
        Manager.mgr_count += 1

    def display_employee(self):
        # X % 6 == 2 -> afisam doar departamentul
        print("Department: ", self.department)

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()


def main():
    print(f"X = {X}, Y = {Y}, X % 6 = {X % 6}")
    print(f"Se creeaza {NR_MANAGERI} manager(i), fiecare cu {NR_TASKURI} task(uri)\n")

    emp1 = Employee("Alin", 5000)
    emp2 = Employee("Maria", 5500)
    angajati = [emp1, emp2]

    manageri = []
    for i in range(NR_MANAGERI):
        taskuri = [f"Task_{i + 1}_{j + 1}" for j in range(NR_TASKURI)]
        mgr = Manager(f"Manager_{i + 1}", 8000, taskuri, "Team Lead", DEPARTAMENT)
        manageri.append(mgr)


    print("display_employee pentru obiectele Employee:")
    for ang in angajati:
        ang.display_employee()

    print("\ndisplay_employee pentru obiectele Manager:")
    for mgr in manageri:
        mgr.display_employee()
        print("  taskuri:", mgr.tasks)
    

    print("\nemp_count citit din instanta Employee:", emp1.emp_count)
    print("emp_count citit din instanta Manager: ", manageri[0].emp_count)
    print("mgr_count:", Manager.mgr_count)


if __name__ == "__main__":
    main()
