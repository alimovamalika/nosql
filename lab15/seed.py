
from database import connect_db

collection = connect_db()

collection.delete_many({})

data = []

for i in range(1000):
    data.append({
        "user_id": 1000 + i,
        "slot_id": 5000 + i,
        "date": "2026-12-15",
        "time": "10:00",
        "status": "active"
    })

collection.insert_many(data)

print("Загружено записей:", collection.count_documents({}))
