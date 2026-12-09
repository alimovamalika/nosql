
from database import connect_db
from booking import (
    create_booking,
    get_bookings,
    cancel_booking
)

def main():
    connect_db()

    while True:
        print("\n===== СИСТЕМА БРОНИРОВАНИЯ =====")
        print("1. Создать бронирование")
        print("2. Посмотреть бронирования")
        print("3. Отменить бронирование")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            user = int(input("ID пользователя: "))
            slot = int(input("ID слота: "))
            date = input("Дата: ")
            time = input("Время: ")

            print(create_booking(user, slot, date, time))

        elif choice == "2":
            user = int(input("ID пользователя: "))

            for booking in get_bookings(user):
                print(booking)

        elif choice == "3":
            user = int(input("ID пользователя: "))
            slot = int(input("ID слота: "))

            print(cancel_booking(user, slot))

        elif choice == "0":
            print("Программа завершена")
            break

        else:
            print("Неверный выбор")


if __name__ == "__main__":
    main()
