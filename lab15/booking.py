
from database import bookings
from pymongo.errors import DuplicateKeyError

def create_booking(user_id, slot_id, date, time):
    booking = {
        "user_id": user_id,
        "slot_id": slot_id,
        "date": date,
        "time": time,
        "status": "active"
    }

    try:
        bookings.insert_one(booking)
        return "Бронирование успешно создано"

    except DuplicateKeyError:
        return "Ошибка: этот слот уже занят"


def get_bookings(user_id):
    return list(
        bookings.find(
            {"user_id": user_id},
            {"_id": 0}
        )
    )


def cancel_booking(user_id, slot_id):
    result = bookings.update_one(
        {
            "user_id": user_id,
            "slot_id": slot_id,
            "status": "active"
        },
        {
            "$set": {"status": "cancelled"}
        }
    )

    if result.modified_count:
        return "Бронирование отменено"

    return "Активное бронирование не найдено"


def get_available_slots():
    return list(
        bookings.find(
            {"status": "cancelled"},
            {"_id": 0}
        )
    )
