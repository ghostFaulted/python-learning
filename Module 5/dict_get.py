xp_table = {"login": 10, "quest": 50, "bugfix": 120}
events = ["login", "logout", "quest", "unknown"]
unknown_count = 0
total_xp = 0

for event in events:
    xp = xp_table.get(event)
    if xp is None:
        unknown_count += 1
    else:
        total_xp += xp

print(f"Total XP: {total_xp}")
print(f"Unknown events: {unknown_count}")
print(f"VIP bonus: {xp_table.get('vip_bonus', 0)}")