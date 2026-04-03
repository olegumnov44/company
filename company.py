"""
В этот раз у нас есть компания, в ней отделы, в отделах люди. У людей есть имя, должность и зарплата.

Ваши задачи такие:
1. Вывести названия всех отделов
2. Вывести имена всех сотрудников компании.
3. Вывести имена всех сотрудников компании с указанием отдела, в котором они работают.
4. Вывести имена всех сотрудников компании, которые получают больше 100к.
5. Вывести позиции, на которых люди получают меньше 80к (можно с повторениями).
6. Посчитать, сколько денег в месяц уходит на каждый отдел – и вывести вместе с названием отдела

Второй уровень:
7. Вывести названия отделов с указанием минимальной зарплаты в нём.
8. Вывести названия отделов с указанием минимальной, средней и максимальной зарплаты в нём.
9. Вывести среднюю зарплату по всей компании.
10. Вывести названия должностей, которые получают больше 90к без повторений.
11. Посчитать среднюю зарплату по каждому отделу среди девушек (их зовут Мишель, Николь, Кристина и Кейтлин).
12. Вывести без повторений имена людей, чьи фамилии заканчиваются на гласную букву.

Третий уровень:
Теперь вам пригодится ещё список taxes, в котором хранится информация о налогах на сотрудников из разных департаметов.
Если department None, значит, этот налог применяется ко всем сотрудникам компании.
Иначе он применяется только к сотрудникам департмента, название которого совпадает с тем, что записано по ключу department.
К одному сотруднику может применяться несколько налогов.

13. Вывести список отделов со средним налогом на сотрудников этого отдела.
14. Вывести список всех сотредников с указанием зарплаты "на руки" и зарплаты с учётом налогов.
15. Вывести список отделов, отсортированный по месячной налоговой нагрузки.
16. Вывести всех сотрудников, за которых компания платит больше 100к налогов в год.
17. Вывести имя и фамилию сотрудника, за которого компания платит меньше всего налогов.
"""

departments = [
    {
        "title": "HR department",
        "employers": [
            {"first_name": "Daniel", "last_name": "Berger", "position": "Junior HR", "salary_rub": 50000},
            {"first_name": "Michelle", "last_name": "Frey", "position": "Middle HR", "salary_rub": 75000},
            {"first_name": "Kevin", "last_name": "Jimenez", "position": "Middle HR", "salary_rub": 70000},
            {"first_name": "Nicole", "last_name": "Riley", "position": "HRD", "salary_rub": 120000},
        ]
    },
    {
        "title": "IT department",
        "employers": [
            {"first_name": "Christina", "last_name": "Walker", "position": "Python dev", "salary_rub": 80000},
            {"first_name": "Michelle", "last_name": "Gilbert", "position": "JS dev", "salary_rub": 85000},
            {"first_name": "Caitlin", "last_name": "Bradley", "position": "Teamlead", "salary_rub": 950000},
            {"first_name": "Brian", "last_name": "Hartman", "position": "CTO", "salary_rub": 130000},
        ]
    },
]

taxes = [
    {"department": None, "name": "vat", "value_percents": 13},
    {"department": "IT Department", "name": "hiring", "value_percents": 6},
    {"department": "BizDev Department", "name": "sales", "value_percents": 20},
]

print("="*40, "\t\tКомпания", "="*40, sep='\n')

# 1. Вывести названия всех отделов
print("== 1. Отделы ==")
for index, department in enumerate(departments,1):
    print(f"Отдел {index}:", department["title"])

# 2. Вывести имена всех сотрудников компании.
print("== 2. Сотрудники ==")
for index1, department in enumerate(departments, 1):
    for index2, employer in enumerate(department["employers"], 1):
        print(f"Сотрудник {index1}.{index2}: {employer["first_name"]} {employer["last_name"]}") 

# 3. Вывести имена всех сотрудников компании с указанием отдела, в котором они работают.
print("== 3. Сотрудники по отделам ==")
for department in departments:
    for employer in department["employers"]:
        print(f"{employer["first_name"]} {employer["last_name"]} в {department['title']}")

# 4. Вывести имена всех сотрудников компании, которые получают больше 100к.
print("== 4. Сотрудники с з/п более 100 кР ==")
for department in departments:
    for employer in department["employers"]:
        if employer["salary_rub"] > 100000:
            print(employer["first_name"], employer["last_name"])

# 5. Вывести позиции, на которых люди получают меньше 80к (можно с повторениями).       
print("== 5. Позиции с з/п менее 80 кР ==")
for department in departments:
    for employer in department["employers"]:
        if employer["salary_rub"] < 80000:
            print(employer["position"])

# 6. Посчитать, сколько денег в месяц уходит на каждый отдел – и вывести вместе с названием отдела             
print("== 6. Затраты з/п на отдел ==")
for department in departments:
    salary_per_month = 0
    for employer in department["employers"]:
        salary_per_month += employer["salary_rub"]
    print(f"Зарплата на отдел {department['title']} в месяц:", salary_per_month)

# 7. Вывести названия отделов с указанием минимальной зарплаты в нём.
print("== 7. Отдел с мин. з/п в нём ==")
for department in departments:
    salaries = [employer["salary_rub"] for employer in department["employers"]]
    print(f"Минимальная зарплата в отделе {department['title']}:", min(salaries))

# 8. Вывести названия отделов с указанием минимальной, средней и максимальной зарплаты в нём.
print("== 8. Отдел с минимальной, средней и максимальной з/п в нём ==")
for department in departments:
    salaries = [employer["salary_rub"] for employer in department["employers"]]
    print(f"мин/ср/макс з/п в отделе {department['title']}:", min(salaries), sum(salaries)/len(salaries), max(salaries))

# 9. Вывести среднюю зарплату по всей компании.
print("== 9. Средняя зарплата во всей компании ==")
salaries = []
for department in departments:
    salaries += [employer["salary_rub"] for employer in department["employers"]]
print("Средняя зарплата в компании:", sum(salaries)/len(salaries))

# 10. Вывести названия должностей, которые получают больше 90к без повторений.
print("== 10. Список должностей с з/п более 90 кР (без повторов) ==")
positions = set()
for department in departments:
    for employer in department["employers"]:
        if employer["salary_rub"] > 90000:
            positions.add(employer["position"])    
print("Список должностей с з/п более 90 кР:", ', '.join(sorted(positions)))

# 11. Посчитать среднюю зарплату по каждому отделу среди девушек (их зовут Мишель, Николь, Кристина и Кейтлин).
print("== 11. Отдел со средней женской з/п в нём ==")
for department in departments:
    women_names = ["Nicole", "Michelle", "Christina", "Caitlin"]
    girls_salaries = [employer["salary_rub"] for employer in department["employers"] if employer["first_name"] in women_names]
    print(f"Средняя женская зарплата в отделе {department['title']}:", round(sum(girls_salaries)/len(girls_salaries), 2))

# 12. Вывести без повторений имена людей, чьи фамилии заканчиваются на гласную букву.    
print("== 12. Список имён с последней гласной буквой в фамилии (без повторов) ==")
first_names = set()
vowels = ['a','e','i','o','u','y']
for department in departments:
    for employer in department["employers"]:
        last_symbol = employer["last_name"][-1].lower()
        #print(last_symbol)
        if last_symbol in vowels:
            first_names.add(employer["first_name"])    
print("Список имён с последней гласной буквой в фамилии:", ', '.join(sorted(first_names)))

# 13. Вывести список отделов со средним налогом на сотрудников этого отдела.
print("== 13. Средний налог на сотрудника по отделам ==")

def get_tax_percent_for_department(dept_name):
    """Возвращает сумму налогов для отдела (в процентах)"""
    tax_sum = 0
    dept_name_lower = dept_name.lower()
    for tax in taxes:
        if tax["department"] is None or tax["department"].lower() == dept_name_lower:
            tax_sum += tax["value_percents"]
    return tax_sum

for department in departments:
    dept_title = department["title"]
    # Для каждого сотрудника налог одинаковый (в рамках отдела)
    tax_percent = get_tax_percent_for_department(dept_title)
    print(f"{dept_title}: средний налог {tax_percent:.2f}%")
    
# 14. Вывести список всех сотредников с указанием зарплаты "на руки" и зарплаты с учётом налогов.
print("== 14. Все сотрудники компании с з/п до вычета налогов и после ==")
for index1, department in enumerate(departments, 1):
    for index2, employer in enumerate(department["employers"], 1):
        tax_percent = get_tax_percent_for_department(dept_title) / 100
        print(f"Сотрудник {index1}.{index2}: {employer["first_name"]} {employer["last_name"]} \
              \t з/п до вычета налогов: {employer["salary_rub"]} после вычета: {employer["salary_rub"] - tax_percent*employer["salary_rub"]}") 

# 15. Вывести список отделов, отсортированный по месячной налоговой нагрузки.
print("== 15. Отделы по месячной налоговой нагрузке ==")
# Список для хранения (название отдела, месячная налоговая нагрузка)
dept_tax_burden = []
for department in departments:
    dept_title = department["title"]
    dept_title_lower = dept_title.lower() 
    # Считаем общий процент налогов для отдела
    dept_tax_percent = get_tax_percent_for_department(dept_title)  
    # Считаем месячную налоговую нагрузку по отделу
    monthly_tax_burden = 0
    for employer in department["employers"]:
        salary = employer["salary_rub"]
        monthly_tax_burden += salary * dept_tax_percent / 100   
    dept_tax_burden.append((dept_title, monthly_tax_burden))

# Сортируем по налоговой нагрузке (по возрастанию)
dept_tax_burden.sort(key=lambda x: x[1])

# Выводим результат
for dept_name, burden in dept_tax_burden:
    print(f"{dept_name}: {burden:.2f} руб/мес")

# 16. Вывести всех сотрудников, за которых компания платит больше 100к налогов в год.
print("== 16. Сотрудники с годовыми налогами более 100 кР ==")
for department in departments:
    dept_title = department["title"]
    tax_percent = get_tax_percent_for_department(dept_title)   
    for employer in department["employers"]:
        yearly_tax = employer["salary_rub"] * tax_percent / 100 * 12
        if yearly_tax > 100000:
            print(f"{employer['first_name']} {employer['last_name']}:   \t {yearly_tax:.2f} руб/год")
            
# 17. Вывести имя и фамилию сотрудника, за которого компания платит меньше всего налогов.
print("== 17. Сотрудник с минимальными налогами ==")
min_tax = float('inf')
min_employees = []
for department in departments:
    # Считаем процент налогов для отдела
    dept_tax_percent = get_tax_percent_for_department(department["title"])      
    # Проверяем каждого сотрудника
    for employer in department["employers"]:
        monthly_tax = employer["salary_rub"] * dept_tax_percent / 100    
        if monthly_tax < min_tax:
            min_tax = monthly_tax
            min_employees = [(employer["first_name"], employer["last_name"], monthly_tax)]
        elif monthly_tax == min_tax:
            min_employees.append((employer["first_name"], employer["last_name"], monthly_tax))

# Выводим результат
for first_name, last_name, tax_amount in min_employees:
    print(f"{first_name} {last_name}: {tax_amount:.2f} руб/мес")