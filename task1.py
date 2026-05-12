import re

def sort_logic(word):
    ukr_alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
    lower_word = word.lower()
    
    if not lower_word:
        return (3, "")

    first_char = lower_word[0]

    # Пріоритет 0: Українські літери
    if first_char in ukr_alphabet:
        return (0, lower_word)
    # Пріоритет 1: Латинські літери
    elif 'a' <= first_char <= 'z':
        return (1, lower_word)
    # Пріоритет 2: Все інше
    else:
        return (2, lower_word)

def main():
    try:
        # Читання з файлу
        with open("data.txt", "r", encoding="utf-8") as f:
            text = f.read()
        
        print("--- Оригінальний текст ---")
        print(text)

        # Отримуємо список слів без розділових знаків
        words = re.findall(r'\b\w+\b', text)

        # Сортуємо за нашою логікою
        sorted_words = sorted(words, key=sort_logic)

        print("\n--- Відсортований список слів ---")
        print(sorted_words)

    except FileNotFoundError:
        print("Помилка: Файл data.txt не знайдено!")

if __name__ == "__main__":
    main()