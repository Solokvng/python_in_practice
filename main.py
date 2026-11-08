n = int(input())
entries = []

for _ in range(n):
    name, ms = input().split()
    entries.append((name, int(ms)))

# 1. Sort entries: primary key is time (ms) ascending, secondary key is name alphabetical
entries.sort(key=lambda x: (x[1], x[0]))

# 2. Print the top entries (up to 3) for the podium
for i, (name, ms) in enumerate(entries[:3], start=1):
    print(f"{i}. {name} {ms}")

# 3. Print the slowest entry (the last one in the sorted list)
slowest_name, slowest_ms = entries[-1]
print(f"slowest: {slowest_name} {slowest_ms}")

# 4. Print the gap between the slowest and fastest times
fastest_ms = entries[0][1]
gap = slowest_ms - fastest_ms
print(f"gap: {gap}")