import json
import os

def main():
    data = {
        "Степаненко": ["Дарина", "Федорівна", 2006],
        "Шевченко": ["Тарас", "Григорович", 1814],
        "Костенко": ["Ліна", "Василівна", 1930],
        "Франко": ["Іван", "Якович", 1856],
        "Українка": ["Леся", "Петрівна", 1871],
        "Стус": ["Василь", "Семенович", 1938],
        "Сковорода": ["Григорій", "Савич", 1722],
        "Гончар": ["Олесь", "Терентійович", 1918],
        "Коцюбинський": ["Михайло", "Михайлович", 1864],
        "Симоненко": ["Василь", "Андрійович", 1935]
    }

    filename = "data.json"

    # Запис у JSON
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    
    print(f"Дані успішно записані у {filename}\n")

    # Читання та вивід у термінал
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            loaded_data = json.load(f)
        
        print("Вивід даних із JSON:")
        print("-" * 30)
        
        for surname, details in loaded_data.items():
            print(f"Прізвище: {surname}")
            print(f"  Ім'я: {details[0]}")
            print(f"  По батькові: {details[1]}")
            print(f"  Рік народження: {details[2]}")
            print("-" * 30) # Розділювач між записами
    else:
        print("Файл не знайдено!")

if __name__ == "__main__":
    main()