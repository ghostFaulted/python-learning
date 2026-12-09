penalties = {"olena": 50, "taras": 100, "dmytro": 30, "iryna": 75}
amnesty_list = ["taras", "maks", "iryna"]
cleared_total = 0
cleared_players = []
not_found = []

for player in amnesty_list:
    penalty = penalties.pop(player, None)
    if penalty is not None:
        cleared_total += penalty
        cleared_players.append(player)
    else:
        not_found.append(player)

print(f"Cleared total: {cleared_total}")
print(f"Cleared players: {cleared_players}")
print(f"Not found: {not_found}")
print(f"Remaining penalties: {penalties}")