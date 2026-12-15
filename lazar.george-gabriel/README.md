# Tema de parcurs – Python

**Student:** Lazăr George-Gabriel
**Echipa:** E11

## Structura folderului

```
lazar.george-gabriel/
├── README.md              <- documentatia (acest fisier)
├── requirements.txt       <- modulele necesare
├── problema1/
│   ├── employee.py        <- clasa Employee + clasa Manager (rezolvarea)
│   └── test_employee.py   <- teste automate cu pytest (bonus)
└── problema2/
    ├── data.csv           <- datele primite
    ├── grafice.py         <- citire CSV + cele 3 grafice (rezolvarea)
    └── gui_tkinter.py     <- interfata grafica nativa (bonus)
```

---

## 1. Prerequisites & run

### Ce trebuie instalat

1. **Python 3.8 sau mai nou** (de pe python.org). Pe Windows, la instalare se bifeaza „Add Python to PATH”. `tkinter` vine inclus cu Python pe Windows; pe Linux se instaleaza separat (`sudo apt install python3-tk`).
2. **Mediul virtual (venv)**. Un mediu virtual este un folder separat pentru proiect, cu propriul Python si propriile module, astfel incat modulele instalate pentru tema sa nu se amestece cu restul calculatorului. Din folderul `lazar.george-gabriel` se ruleaza in cmd:

```
python -m venv .venv
.venv\Scripts\activate
```

Prima comanda creeaza mediul virtual in folderul `.venv`, iar a doua il activeaza (la inceputul liniei apare `(.venv)`). La rularile urmatoare este suficienta doar comanda de activare.

3. **Modulele externe** `pandas`, `matplotlib` si `pytest`, instalate in mediul virtual activat:

```
pip install -r requirements.txt
```

Nu e nevoie de alta configurare. Fisierul `data.csv` trebuie sa ramana in folderul `problema2`, langa `grafice.py`; calea lui e calculata automat fata de fisierul Python, deci programul merge indiferent din ce folder e pornit.

### Cum se ruleaza

| Ce rulez | Comanda (din folderul `lazar.george-gabriel`) |
|---|---|
| Problema 1 | `python problema1/employee.py` |
| Testele pentru problema 1 | `python -m pytest problema1` |
| Problema 2 (cele 3 grafice intr-o fereastra matplotlib) | `python problema2/grafice.py` |
| Problema 2 in interfata grafica tkinter (bonus) | `python problema2/gui_tkinter.py` |

Niciun program nu primeste parametri.

### Rezultatul asteptat la problema 1

```
X = 14, Y = 5, X % 6 = 2
Se creeaza 1 manager(i), fiecare cu 1 task(uri)

display_employee pentru obiectele Employee:
Name :  Alin , Salary:  5000
Name :  Maria , Salary:  5500

display_employee pentru obiectele Manager:
Department:  E11_Lazar
  taskuri: {'Task_1_1': 'New'}

emp_count citit din instanta Employee: 3
emp_count citit din instanta Manager:  3
mgr_count: 1
```

---

## 2. Explicatie

### Calculul lui X si Y

- **X** = numarul de litere din toate prenumele, inclusiv cratimele: `George-Gabriel` = 6 + 1 + 7 = **14**
- **Y** = numarul de litere din numele de familie: `Lazăr` = **5**
- **X % 6** = 14 % 6 = **2** (14 = 2·6 + 2)

Asadar, cerintele mele sunt:

- **Problema 1:** in clasa `Manager`, metoda `display_employee` afiseaza **doar departamentul**. Se creeaza **Y/5 = 1** obiect `Manager`, cu **Y/6 taskuri**. Y/6 = 5/6 ≈ 0,83 nu e numar intreg; cu impartire intreaga (`5 // 6`) ar iesi 0 taskuri, ceea ce ar face cerinta fara sens. Am rotunjit in sus cu `math.ceil`, deci **1 task** (si `round(5/6)` da tot 1).
- **Problema 2:** primele **X = 14** valori si ultimele **Y = 5** valori; graficul ultimelor Y valori are **linie rosie si marker stea albastra**.

### Problema 1 – fisierul `problema1/employee.py`

**Liniile 1–12 – constante calculate**

- Linia 1: `import math` – necesar pentru `math.ceil` (rotunjire in sus).
- Liniile 4–5: `PRENUME` si `NUME_FAMILIE` sunt de tip `str`.
- Liniile 6–7: `X = len(PRENUME)`, `Y = len(NUME_FAMILIE)` – `len()` numara caracterele unui sir, deci X si Y sunt de tip `int`, calculate de program, nu scrise de mana. `len("Lazăr")` da 5, pentru ca in Python 3 sirurile sunt Unicode si „ă” conteaza ca un singur caracter.
- Linia 10: `NR_MANAGERI = Y // 5` – `//` e impartire intreaga, rezultatul e `int` (1). Am folosit `//` pentru ca `range()` cere un `int`; `Y / 5` ar da `float` (1.0) si `range(1.0)` da eroare.
- Linia 11: `NR_TASKURI = math.ceil(Y / 6)` – `Y / 6` e `float` (0.833…), iar `math.ceil` intoarce `int` (1).
- Linia 12: `DEPARTAMENT = "E11_Lazar"` – numarul echipei ca prefix, apoi numele de familie.

**Liniile 15–54 – clasa `Employee` (din fisierul primit)**

Am pastrat clasa primita, cu doua corecturi:

1. **Bug corectat:** in fisierul original, variabila de clasa se numea `empCount`, dar metoda `display_emp_count` folosea `Employee.emp_count`, care nu exista, deci apelul ar fi dat `AttributeError`. Tema cere atributul `emp_count`, asa ca am redenumit variabila in `emp_count` peste tot (liniile 17, 23, 27, 33).
2. Am sters metodele comentate `add_task`/`update_tasks`, care erau dezactivate oricum; `modify_task` face acelasi lucru.

Cum functioneaza clasa:

- Linia 17: `emp_count = 0` este o **variabila de clasa**: exista o singura data, comuna pentru toate obiectele.
- Liniile 19–23: `__init__` este **constructorul**, apelat automat la `Employee(...)`. `self.name`, `self.salary` si `self.tasks` sunt **variabile de instanta**, fiecare obiect are propriile valori. `self.tasks` e un `dict` (cheie = numele taskului, valoare = statusul). Linia 23 creste contorul comun.
- Liniile 32–33: `__del__` este **destructorul**, apelat cand obiectul e sters (ex: `del obiect`); scade contorul.
- `modify_task(task_name, status="New")` adauga sau modifica un task. `status` are valoare implicita `"New"`, deci un task nou are statusul New.
- `display_task(status)` afiseaza doar taskurile care au statusul dat.

**Liniile 57–75 – clasa `Manager` (adaugata de mine)**

- Linia 57: `class Manager(Employee):` – **mostenire**: Manager preia toate atributele si metodele lui Employee (`tasks`, `modify_task`, `update_salary` etc.).
- Linia 59: `mgr_count = 0` – variabila de clasa ceruta, care numara doar managerii.
- Linia 61: constructorul are exact argumentele cerute: `name, salary, task, position, department`. `task` este o **lista** (`list`) de nume de taskuri.
- Linia 62: `super().__init__(name, salary)` apeleaza constructorul din `Employee`. Astfel se seteaza `name`, `salary`, se creeaza dictionarul `tasks` si creste `emp_count`. **Un manager este si angajat**, deci intra si in `emp_count`.
- Liniile 63–64: atributele noi `position` (ex: „Team Lead”) si `department` (`str`).
- Liniile 65–66: pentru fiecare nume din lista `task`, apelez `modify_task` (mostenita), deci fiecare task intra in dictionar cu statusul „New”.
- Linia 67: creste `mgr_count`.
- Liniile 69–71: **suprascriere (override)** a metodei `display_employee`. Pentru ca X % 6 == 2, metoda afiseaza doar departamentul. Cand apelez `display_employee` pe un `Manager`, Python foloseste versiunea din `Manager`; pe un `Employee` se foloseste cea originala. Acesta este **polimorfismul**.
- Liniile 73–75: destructorul scade `mgr_count`, apoi cheama `super().__del__()` ca sa scada si `emp_count`.

**Liniile 78–103 – functia `main()` (programul propriu-zis)**

- Liniile 82–84: doua obiecte `Employee`, puse in lista `angajati` (`list`).
- Liniile 86–90: bucla creeaza `NR_MANAGERI` (1) manageri. La linia 88, o **list comprehension** construieste lista de `NR_TASKURI` nume de taskuri (`["Task_1_1"]`). La linia 89 se creeaza managerul cu pozitia „Team Lead” si departamentul `E11_Lazar_Grosu`.
- Liniile 92–99: se apeleaza `display_employee` pentru toti angajatii si toti managerii, cum cere tema.
- Liniile 101–102: se afiseaza `emp_count` **citit printr-o instanta** `Employee` (`emp1.emp_count`) si printr-o instanta `Manager` (`manageri[0].emp_count`). Ambele dau **3** (2 angajati + 1 manager), pentru ca `emp_count` e variabila de clasa a lui `Employee`, iar `Manager` o mosteneste. Cand o caut printr-un obiect, Python cauta intai in obiect, apoi in clasa lui, apoi in clasa parinte.
- Linia 103: afisez si `mgr_count` = 1.
- `if __name__ == "__main__": main()` – codul din `main()` ruleaza doar cand fisierul e pornit direct, nu si cand e importat (de exemplu, de teste).

### Problema 2 – fisierul `problema2/grafice.py`

- Liniile 3–4: `matplotlib.pyplot` (desenare) si `pandas` (lucrul cu CSV-ul), cum recomanda hint-ul.
- Liniile 7–8: X = 14 si Y = 5, calculate la fel ca la problema 1.
- Liniile 10–12: culorile si markerul pentru X % 6 == 2: linie `"red"`, marker `"blue"`, marker `"*"` (stea).
- Linia 14: `CALE_CSV` este de tip `Path` (din `pathlib`) si arata spre `data.csv` din acelasi folder cu scriptul (`Path(__file__).parent`).
- Liniile 17–18: `pd.read_csv` citeste fisierul si intoarce un **DataFrame** (un tabel pandas cu coloanele Durata, Puls, MaxPuls, Calorii).
- Liniile 21–25: **toate valorile** – selectez cele 4 coloane cu `df[[...]]` si le desenez cu `.plot(ax=ax)`, cate o linie per coloana. Pe axa X este indexul randului (0–168).
- Liniile 28–33: **primele X valori** – `df.head(X)` intoarce primele 14 randuri. Desenez doar Durata, Puls si Calorii, cu marker cerc ca sa se vada fiecare punct.
- Liniile 36–48: **ultimele Y valori** – `df.tail(Y)` intoarce ultimele 5 randuri (indexii 164–168). Desenez cu `ax.plot` doar Durata si Puls, cu linie rosie (`color`), marker stea (`marker="*"`) colorat albastru (`markerfacecolor`, `markeredgecolor`). Ca sa le deosebesc, Durata are linie continua (`"-"`), iar Puls linie punctata (`"--"`). Dictionarul `stiluri` (linia 38) leaga fiecare coloana de stilul ei.
- Liniile 51–58: `main()` citeste datele, face o figura cu 3 grafice unul sub altul (`plt.subplots(3, 1)`), le deseneaza si le afiseaza cu `plt.show()`.

**Observatie despre date:** 5 randuri nu au valoare la Calorii. pandas le citeste ca `NaN` (lipsa), iar matplotlib lasa acolo o intrerupere in linie; de aceea linia rosie din primul grafic are cateva goluri.

---

## 3. Bonificatii

### Bonus 1 – interfata nativa (problema 2): `problema2/gui_tkinter.py`

Fereastra **tkinter** cu 3 tab-uri (`ttk.Notebook`), cate unul pentru fiecare grafic. Graficele matplotlib sunt puse in fereastra cu `FigureCanvasTkAgg`, iar `NavigationToolbar2Tk` adauga bara de zoom, deplasare si salvare a imaginii. Fisierul reutilizeaza functiile din `grafice.py` (import), deci nu dubleaza codul.

### Bonus 2 – teste cu pytest (problema 1): `problema1/test_employee.py`

10 teste. pytest gaseste automat fisierele `test_*.py` si functiile `test_*`
   
comanda pentru rulare : py -m pytest -v

| Test | Ce verifica |
|---|---|
| `test_x_si_y` | X = 14, Y = 5, X % 6 = 2, 1 manager, 1 task |
| `test_emp_count_creste_la_creare` | `emp_count` creste cu 1 la crearea unui `Employee` |
| `test_emp_count_scade_la_stergere` | `emp_count` scade cu 1 dupa `del` |
| `test_manager_creste_ambele_contoare` | un `Manager` creste si `mgr_count`, si `emp_count` |
| `test_manager_este_employee` | `isinstance(manager, Employee)` e adevarat (mostenire) |
| `test_manager_primeste_taskurile_cu_status_new` | taskurile date la constructor primesc statusul „New” |
| `test_display_employee_manager_afiseaza_doar_departamentul` | iesirea contine departamentul, dar nu numele si salariul |
| `test_display_employee_employee_neschimbat` | la `Employee` metoda afiseaza tot nume si salariu |
| `test_update_salary` | salariul se schimba corect |
| `test_display_task_filtreaza_dupa_status` | se afiseaza doar taskurile cu statusul cerut |

`capsys` este un *fixture* pytest care captureaza ce se afiseaza cu `print`, ca sa putem verifica textul. Testele compara contoarele „inainte” si „dupa”, nu valori fixe, pentru ca toate obiectele create in teste folosesc acelasi contor de clasa.

### Bonus 3 – git / GitHub

Pe GitHub, solutia mea se afla in branch-ul `lazar.george-gabriel`, in folderul `lazar.george-gabriel/`, cu subfolderele `problema1/` si `problema2/`.

URL repository: https://github.com/georgee01/tema_de_parcurs-Python/tree/lazar.george-gabriel/lazar.george-gabriel

---

## 4. Referinte bibliografice

Din materialele cursului:

- calp.python.extras (Files > Class.Materials) – clase, mostenire
- https://www.w3schools.com/python/pandas/default.asp – `read_csv`, `head`, `tail`
- https://www.w3schools.com/python/matplotlib_intro.asp – `plot`, markeri, culori
- https://www.tutorialspoint.com/pytest/index.htm – pytest

Alte referinte (pentru bonus):

- https://docs.python.org/3/tutorial/classes.html – tutorialul oficial Python despre clase, variabile de clasa/instanta si mostenire
- https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html – documentatia oficiala `read_csv`
- https://matplotlib.org/stable/api/markers_api.html – lista oficiala de markeri matplotlib (`*` = stea)
- https://matplotlib.org/stable/gallery/user_interfaces/embedding_in_tk_sgskip.html – exemplul oficial matplotlib pentru grafic in tkinter
- https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html – `capsys` in pytest
- https://docs.python.org/3/library/tkinter.ttk.html – `ttk.Notebook`

Asistent AI folosit: Claude (Anthropic). Link conversatie: https://claude.ai/share/0115729e-1838-4b09-ba84-b867c48341e4
