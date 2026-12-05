groups = ["Alpha", "Beta", "Gamma", "Delta"]
scores = [450, 310, 520, 290]
disqualified = ["Beta", "Delta"]
active_groups = []
active_total = 0

for name, score in zip(groups, scores):
    if name not in disqualified:
        active_groups.append(name)
        active_total += score

for idx, name in enumerate(active_groups):
    print(f"Active #{idx + 1}: {name}")

print(f"Active total XP: {active_total}")
