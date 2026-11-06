import sys

# Read input lines
lines = sys.stdin.read().splitlines()
if not lines:
    sys.exit(0)

n = int(lines[0])
items = []
history = []  # Stack to store previous states of the list

for i in range(1, n + 1):
    parts = lines[i].split()
    if not parts:
        continue
    cmd = parts[0]

    if cmd == "show":
        if len(items) == 0:
            print("(empty)")
        else:
            print(" ".join(items))

    elif cmd == "undo":
        if len(history) > 0:
            items = history.pop()

    else:
        # Before ANY edit command, save a full snapshot copy of current items
        history.append(list(items))

        if cmd == "add":
            items.append(parts[1])

        elif cmd == "insert":
            idx = int(parts[1])
            val = parts[2]
            items.insert(idx, val)

        elif cmd == "remove":
            val = parts[1]
            if val in items:
                items.remove(val)

        elif cmd == "pop":
            if len(items) > 0:
                items.pop()

        elif cmd == "reverse":
            items.reverse()

        elif cmd == "sort":
            items.sort()