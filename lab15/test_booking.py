
from booking import create_booking, get_bookings
from database import bookings

def test_create_booking():
    bookings.delete_one({"slot_id": 99999})

    result = create_booking(
        1001, 99999, "2026-12-15", "12:00"
    )

    assert result == "Бронирование успешно создано"


def test_duplicate_booking():
    result = create_booking(
        1002, 99999, "2026-12-15", "12:00"
    )

    assert result == "Ошибка: этот слот уже занят"


def test_read_booking():
    result = get_bookings(1001)

    assert len(result) > 0
