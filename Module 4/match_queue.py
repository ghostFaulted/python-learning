lobby_queue = ["andrii", "bohdan", "sofia", "mykola"]
first_player = lobby_queue.pop(0)
dropped_player = lobby_queue.pop()
print(f"Connected: {first_player}")
print(f"Dropped: {dropped_player}")
print(f"Queue: {lobby_queue}")

second_player = lobby_queue.pop(0)
print(second_player)