
import random
import hashlib
from collections import Counter

# ==========================================
# LAB 11 - VARIANT 5
# SUBJECT: LIBRARY
# ==========================================

random.seed(42)

N = 12000
Q = 30000
SHARDS = 3

# ==========================================
# 1. GENERATE DATA (80% ONE GENRE)
# ==========================================

rows = []

for i in range(N):
    if i % 10 < 8:
        genre = 0
    else:
        genre = (i % 4) + 1

    rows.append({
        "event_id": i,
        "reader_id": i % 2500,
        "genre_id": genre,
        "book_id": i % 5000
    })

print("=" * 65)
print("LABORATORY WORK 11 - VARIANT 5")
print("LIBRARY SHARDING SIMULATION")
print("=" * 65)

print("\nTOTAL DOCUMENTS:", len(rows))

genre_stats = Counter(r["genre_id"] for r in rows)

print("\nGENRE DISTRIBUTION:")
for genre, count in sorted(genre_stats.items()):
    print(f"Genre {genre}: {count} ({count/N*100:.1f}%)")


# ==========================================
# 2. SHARDING STRATEGIES
# ==========================================

def stable_hash(value):
    digest = hashlib.sha256(
        str(value).encode()
    ).digest()

    return int.from_bytes(digest[:8], "big")


# Strategy A: Low-cardinality genre_id
def low_card(row):
    return row["genre_id"] % SHARDS


# Strategy B: Hashed reader_id
def hashed_reader(row):
    return stable_hash(row["reader_id"]) % SHARDS


# Strategy C: Range-based event_id
def range_event(row):
    return min(
        row["event_id"] // (N // SHARDS),
        SHARDS - 1
    )


strategies = [
    ("genre_id", low_card),
    ("hashed_reader_id", hashed_reader),
    ("range_event_id", range_event)
]


# ==========================================
# 3. GENERATE QUERIES
# ==========================================

# Uniform workload
uniform_queries = random.choices(rows, k=Q)

# Hot workload: 60% requests to genre 0
hot_rows = [
    row for row in rows
    if row["genre_id"] == 0
]

hot_queries = [
    random.choice(hot_rows)
    if random.random() < 0.6
    else random.choice(rows)
    for _ in range(Q)
]


# ==========================================
# 4. DISTRIBUTION ANALYSIS
# ==========================================

def analyze(name, strategy, queries):

    document_counts = Counter(
        strategy(row) for row in rows
    )

    query_counts = Counter(
        strategy(row) for row in queries
    )

    documents = [
        document_counts[i]
        for i in range(SHARDS)
    ]

    requests = [
        query_counts[i]
        for i in range(SHARDS)
    ]

    doc_ratio = max(documents) / (
        sum(documents) / SHARDS
    )

    query_ratio = max(requests) / (
        sum(requests) / SHARDS
    )

    max_min = (
        max(requests) / min(requests)
        if min(requests) > 0 else float("inf")
    )

    print("\n" + "-" * 65)
    print("STRATEGY:", name)

    print("Documents per shard:", documents)
    print("Queries per shard:", requests)

    print("Document Max/Mean:", round(doc_ratio, 2))
    print("Query Max/Mean:", round(query_ratio, 2))
    print("Query Max/Min:", round(max_min, 2))

    return requests


# ==========================================
# 5. RUN EXPERIMENTS
# ==========================================

uniform_results = {}
hot_results = {}

print("\n\nEXPERIMENT 1: UNIFORM WORKLOAD")

for name, strategy in strategies:
    uniform_results[name] = analyze(
        name + " / UNIFORM",
        strategy,
        uniform_queries
    )


print("\n\nEXPERIMENT 2: HOT WORKLOAD")

for name, strategy in strategies:
    hot_results[name] = analyze(
        name + " / HOT",
        strategy,
        hot_queries
    )


# ==========================================
# 6. ACCESS PATTERNS
# ==========================================

access_patterns = [
    ("AP-01", "Get reader history", "reader_id", "Targeted"),
    ("AP-02", "Find books by genre", "genre_id", "Scatter-gather"),
    ("AP-03", "Find events by date", "event_id", "Scatter-gather"),
    ("AP-04", "Create book issue", "reader_id", "Targeted"),
    ("AP-05", "Find reader", "reader_id", "Targeted"),
    ("AP-06", "Popular genres statistics", "genre_id", "Scatter-gather")
]

print("\n\nACCESS PATTERNS")
print("-" * 65)

for ap, description, key, routing in access_patterns:
    print(
        f"{ap}: {description} | "
        f"Key: {key} | Routing: {routing}"
    )


# ==========================================
# 7. COMPARISON TABLE
# ==========================================

print("\n\nFINAL COMPARISON")
print("-" * 65)

print(
    f"{'Strategy':<22}"
    f"{'Uniform Max':<15}"
    f"{'Hot Max':<15}"
)

for name, strategy in strategies:

    u = uniform_results[name]
    h = hot_results[name]

    u_ratio = max(u) / (Q / SHARDS)
    h_ratio = max(h) / (Q / SHARDS)

    print(
        f"{name:<22}"
        f"{u_ratio:<15.2f}"
        f"{h_ratio:<15.2f}"
    )


# ==========================================
# 8. PLOT RESULTS
# ==========================================

try:
    import matplotlib.pyplot as plt

    labels = [
        "Genre ID",
        "Hashed Reader ID",
        "Range Event ID"
    ]

    uniform_max = [
        max(uniform_results[name])
        for name, strategy in strategies
    ]

    hot_max = [
        max(hot_results[name])
        for name, strategy in strategies
    ]

    x = range(len(labels))
    width = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        [i - width / 2 for i in x],
        uniform_max,
        width,
        label="Uniform workload"
    )

    plt.bar(
        [i + width / 2 for i in x],
        hot_max,
        width,
        label="Hot workload"
    )

    plt.xticks(list(x), labels)
    plt.ylabel("Number of queries")
    plt.xlabel("Sharding strategy")

    plt.title(
        "Library Sharding Strategy Comparison"
    )

    plt.legend()
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig("sharding_chart.png", dpi=150)

    plt.show()

    print("\nChart saved: sharding_chart.png")

except ImportError:
    print(
        "\nMatplotlib not installed."
        "\nInstall it using: pip install matplotlib"
    )


# ==========================================
# 9. CONCLUSION
# ==========================================

print("\n" + "=" * 65)
print("CONCLUSION")
print("=" * 65)

print("""
1. genre_id has low cardinality and creates
   an uneven shard distribution.

2. hashed_reader_id distributes readers
   across shards more evenly.

3. range_event_id distributes sequential
   events evenly in this simulation.

4. Hot workload demonstrates the impact
   of uneven data access.

5. Hashed reader_id is a suitable choice
   for the main library query:
   retrieving a reader's borrowing history.

LABORATORY WORK COMPLETED.
""")

print("=" * 65)
