dishes = []

def show_menu():
    print("\n=== Меню ресторану ===")
    print("1. Додати страву")
    print("2. Редагувати страву")
    print("3. Видалити страву")
    print("4. Показати загальну ціну")
    print("0. Вийти")

def main():
    while True:
        show_menu()
        choice = input("\nВаш вибір: ")
        if choice == "1":
            print("функціонал буде додано")
        elif choice == "2":
            print("функціонал буде додано")
        elif choice == "3":
            print("функціонал буде додано")
        elif choice == "4":
            print("функціонал буде додано")
        elif choice == "0":
            print("До побачення")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")

if __name__ == "__main__":
    main()