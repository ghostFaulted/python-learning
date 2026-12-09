active_players = {"olena": "Alpha", "taras": "Beta", "iryna": "Alpha"}
check_list = ["taras", "maks", "Alpha"]

for item in check_list:
    if item in active_players:
        print(f"Found key: {item} (group: {active_players[item]})")
    else:
        print(f"Not a key: {item}")