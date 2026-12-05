# Gate 4
queue = ["p1", "p2", "p3", "p4"]
served = []

for player in range(len(queue)):
    first = queue.pop(0)
    served.append(first)

print(f"Served: {served}")
print(f"Queue left: {queue}")