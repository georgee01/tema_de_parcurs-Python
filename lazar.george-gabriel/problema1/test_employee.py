from employee import Employee, Manager, X, Y, NR_MANAGERI, NR_TASKURI, DEPARTAMENT


def test_x_si_y():
    assert X == 14
    assert Y == 5
    assert X % 6 == 2
    assert NR_MANAGERI == 1
    assert NR_TASKURI == 1


def test_emp_count_creste_la_creare():
    inainte = Employee.emp_count
    e = Employee("Test", 1000)
    assert Employee.emp_count == inainte + 1


def test_emp_count_scade_la_stergere():
    e = Employee("Test", 1000)
    inainte = Employee.emp_count
    del e
    assert Employee.emp_count == inainte - 1


def test_manager_creste_ambele_contoare():
    emp_inainte = Employee.emp_count
    mgr_inainte = Manager.mgr_count
    m = Manager("Sef", 9000, ["T1"], "Dev", DEPARTAMENT)
    assert Manager.mgr_count == mgr_inainte + 1
    assert Employee.emp_count == emp_inainte + 1


def test_manager_este_employee():
    m = Manager("Sef", 9000, [], "QA", DEPARTAMENT)
    assert isinstance(m, Employee)


def test_manager_primeste_taskurile_cu_status_new():
    m = Manager("Sef", 9000, ["T1", "T2"], "Dev", DEPARTAMENT)
    assert m.tasks == {"T1": "New", "T2": "New"}


def test_display_employee_manager_afiseaza_doar_departamentul(capsys):
    m = Manager("Sef", 9000, ["T1"], "Scrum Master", DEPARTAMENT)
    m.display_employee()
    iesire = capsys.readouterr().out
    assert DEPARTAMENT in iesire
    assert "Sef" not in iesire
    assert "9000" not in iesire


def test_display_employee_employee_neschimbat(capsys):
    e = Employee("Ana", 4000)
    e.display_employee()
    iesire = capsys.readouterr().out
    assert "Ana" in iesire and "4000" in iesire


def test_update_salary():
    e = Employee("Ana", 4000)
    e.update_salary(4500)
    assert e.salary == 4500


def test_display_task_filtreaza_dupa_status(capsys):
    e = Employee("Ana", 4000)
    e.modify_task("A")
    e.modify_task("B", "Done")
    e.display_task("Done")
    iesire = capsys.readouterr().out
    assert "B" in iesire.splitlines()
    assert "A" not in iesire.splitlines()
