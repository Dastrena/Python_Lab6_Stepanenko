import urllib.parse
import pyperclip

def decode_internet_link():
    print("--- Програма для декодування інтернет-посилань ---")
    
    example_url = "https://uk.wikipedia.org/wiki/%D0%91%D0%B0%D0%B3%D0%B0%D1%82%D0%BE%D0%BF%D0%BB%D0%B0%D1%82%D1%84%D0%BE%D1%80%D0%BC%D0%BD%D1%96%D1%81%D1%82%D1%8C"
    
    print(f"Вхідне посилання (Формат II):\n{example_url}\n")

    user_input = input("Введіть ваше посилання (або натисніть Enter, щоб використати приклад): ").strip()
    url_to_process = user_input if user_input else example_url

    decoded_url = urllib.parse.unquote(url_to_process)
    
    print(f"\nРезультат перетворення (Формат I):")
    print(decoded_url)
    
    try:
        pyperclip.copy(decoded_url)
        print("\n[Успіх] Посилання скопійовано в буфер обміну! Можете вставити його (Ctrl+V).")
    except Exception as e:
        print(f"\n[Помилка] Не вдалося скопіювати в буфер: {e}")

if __name__ == "__main__":
    decode_internet_link()