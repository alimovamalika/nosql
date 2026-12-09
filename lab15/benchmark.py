
from time import perf_counter
from database import bookings

latencies = []

for i in range(200):
    start = perf_counter()

    bookings.find_one({
        "slot_id": 5000 + i
    })

    latencies.append(
        (perf_counter() - start) * 1000
    )

latencies.sort()

print("P50:", latencies[99], "ms")
print("P95:", latencies[189], "ms")
print("P99:", latencies[197], "ms")
