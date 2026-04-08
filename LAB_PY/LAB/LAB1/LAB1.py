# Студенты
students_data = [
    {
        "name": "Александра",
        "group": "2101",
        "age": 20,
        "marks": [5, 5, 5, 4, 5]
    },
    {
        "name": "Дмитрий",
        "group": "2102",
        "age": 19,
        "marks": [4, 4, 4, 4, 3]
    },
    {
        "name": "Екатерина",
        "group": "2101",
        "age": 18,
        "marks": [5, 4, 5, 5, 5]
    },
    {
        "name": "Максим",
        "group": "2103",
        "age": 21,
        "marks": [3, 3, 4, 3, 4]
    },
    {
        "name": "Анна",
        "group": "2102",
        "age": 19,
        "marks": [5, 5, 5, 5, 4]
    },
    {
        "name": "Артём",
        "group": "2101",
        "age": 20,
        "marks": [4, 4, 3, 4, 4]
    }
]

def display_table(people):
    """Красивый вывод списка студентов в виде таблицы"""
    # Заголовок таблицы с разделителями
	
    print("╔" + "═" * 22 + "╦" + "═" * 12 + "╦" + "═" * 10 + "╦" + "═" * 27 + "╗")
    print(f"║ {'Имя студента':^20} ║ {'Группа':^10} ║ {'Возраст':^8} ║ {'Оценки':^25} ║")
    print("╠" + "═" * 22 + "╬" + "═" * 12 + "╬" + "═" * 10 + "╬" + "═" * 27 + "╣")
    
    for person in people:
        # Преобразуем список оценок в строку
        marks_str = ", ".join(map(str, person["marks"]))
        
        # Выводим строку с данными
        print(f"║ {person['name']:<20} ║ {person['group']:^10} ║ {person['age']:^8} ║ {marks_str:<25} ║")
    
    print("╚" + "═" * 22 + "╩" + "═" * 12 + "╩" + "═" * 10 + "╩" + "═" * 27 + "╝\n")



def filter_by_average_score(group, threshold):
    """
    Отбор студентов по среднему баллу
    
    Параметры:
    group - список студентов
    threshold - минимальное значение среднего балла
    
    Возвращает:
    отфильтрованный список студентов
    """
    result_list = []
    
    for person in group:
        scores = person["marks"]
        avg_score = sum(scores) / len(scores)
        
        if avg_score >= threshold:
            result_list.append(person)
    
    return result_list


# Вывод всех студентов
print("     ВЕСЬ СПИСОК СТУДЕНТОВ")
display_table(students_data)

# Фильтрация: средний балл >= 4.5
print("     ОТЛИЧНИКИ (средний балл ≥ 4.5)")
excellent_students = filter_by_average_score(students_data, 4.5)
display_table(excellent_students)

# Фильтрация: средний балл >= 4.0
print("     ХОРОШИСТЫ (средний балл ≥ 4.0)")
good_students = filter_by_average_score(students_data, 4.0)
display_table(good_students)

# Фильтрация: средний балл >= 3.5
print("     ТРОЕЧНИКИ И ВЫШЕ (средний балл ≥ 3.5)")
average_students = filter_by_average_score(students_data, 3.5)
display_table(average_students)