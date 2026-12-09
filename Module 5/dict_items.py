player_scores = {
    "olena": 420,
    "taras": 180,
    "iryna": 510,
    "dmytro": 290,
    "maks": 350,
}
total_xp = 0
top_players = []

for player, score in player_scores.items():
    total_xp += score
    if score >= 300:
        top_players.append(player)
        print(f"Qualified: {player} ({score} XP)")

print(f"Total XP: {total_xp}")
print(f"Top players: {top_players}")