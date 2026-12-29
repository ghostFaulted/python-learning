team_xp = {"Alpha": 300, "Beta": 150, "Gamma": 420}
events = [("Alpha", 50), ("Delta", 100), ("Beta", 25)]
banned = ["Gamma", "Epsilon"]
removed_xp = 0

for team, points in events:
    if team in team_xp:
        team_xp[team] += points
    else:
        team_xp[team] = points

omega_xp = team_xp.get("Omega", 0)

for team in banned:
    xp = team_xp.pop(team, None)
    if xp is not None:
        removed_xp += xp

print(f"Omega XP: {omega_xp}")
print(f"Removed XP: {removed_xp}")

for team, xp in team_xp.items():
    print(f"Team {team}: {xp} XP")
