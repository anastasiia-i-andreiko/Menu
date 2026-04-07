dishes = []

def show_menu():
    print("\n=== Меню ресторану ===")
    print("1. Додати страву")
    print("2. Редагувати страву")
    print("3. Видалити страву")
    print("4. Показати загальну ціну")
    print("5. Показати меню по категоріях")
    print("0. Вийти")

def find_dish(name):
    for dish in dishes:
        if dish["name"].lower() == name.lower():
            return dish
    return None

def edit_dish():
    name = input("Введіть назву страви для редагування: ")
    dish = find_dish(name)

    if not dish:
        print("Страву не знайдено")
        return

    print("Страву знайдено")

    new_price = input("Нова ціна (Enter щоб пропустити): ")
    new_desc = input("Новий опис (Enter щоб пропустити): ")
    new_category = input("Нова категорія (Enter щоб пропустити): ")

    if new_price:
        try:
            new_price = float(new_price)
            if new_price < 0:
                print("Ціна не може бути від'ємною")
            else:
                dish["price"] = new_price
        except:
            print("Невірний формат ціни")

    if new_desc:
        dish["description"] = new_desc

    if new_category:
        dish["category"] = new_category

    print("Страву оновлено")

def show_by_category():
    if not dishes:
        print("Меню порожнє")
        return

    categories = {}

    for dish in dishes:
        cat = dish.get("category", "Інше")
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(dish)

    for cat, items in categories.items():
        print(f"\n=== {cat.upper()} ===")
        for dish in items:
            print(f"{dish['name']}")
            print(f"{dish.get('price', 0)} грн")
            print(f"{dish.get('description', '—')}")
            print("-" * 25)

def main():
    while True:
        show_menu()
        choice = input("\nВаш вибір: ")
        if choice == "1":
            print("функціонал буде додано")
        elif choice == "2":
            edit_dish() 
        elif choice == "3":
            print("функціонал буде додано")
        elif choice == "4":
            print("функціонал буде додано")
        elif choice == "5":
            show_by_category() 
        elif choice == "0":
            print("До побачення")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")

if __name__ == "__main__":
    main()