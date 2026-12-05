players = ["olena", "taras", "iryna", "maks", "ana"]
raw_sessions = [
    [120, 80, 100],
    [50, -10, 40],
    [200, 150, 100],
    [30, 0, 20],
    [190, 110, 100],
]

valid_results = []
rejected_players = []

for player, session in zip(players, raw_sessions):
    player_total = 0
    is_valid = True
    for score in session:
        if score <= 0:
            is_valid = False
        if is_valid:
            player_total += score
    if is_valid:
        valid_results.append((player, player_total))
    else:
        rejected_players.append(player)

print(f"Valid: {valid_results}")
print(f"Rejected: {rejected_players}")

mvp_names = []
valid_totals = []

for name, total in valid_results:
    if total >= 400:
        mvp_names.append(name)
    valid_totals.append(total)

sorted_mvps = sorted(mvp_names, key=len)
ranked_totals = sorted(valid_totals, reverse=True)
print(f"MVPs (by length): {sorted_mvps}")
print(f"Ranked totals: {ranked_totals}")

top_two_scores = ranked_totals[:2]
print(f"Top 2 totals: {top_two_scores}")
for idx, name in enumerate(sorted_mvps):
    print(f"MVP #{idx + 1}: {name}")
retry_queue = rejected_players.copy()
while retry_queue:
    print(f"Retrying: {retry_queue.pop(0)}")
print(f"Original rejected intact: {rejected_players}")