player_stats = {"level": 1, "xp": 0}
initial_id = id(player_stats)
player_stats["xp"] += 250
player_stats["level"] = 2
player_stats["rank"] = "Bronze"

print(f"Stats: {player_stats}")
print(f"Same object: {initial_id == id(player_stats)}")
