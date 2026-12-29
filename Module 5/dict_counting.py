event_log = [
    "login", "quest_done", "login", "quiz_pass",
    "quest_done", "login", "quiz_pass", "quest_done", "quest_done"
]

event_counts = {}
for event in event_log:
    event_counts[event] = event_counts.get(event, 0) + 1

print(f"Raw counts: {event_counts}")
for event, count in event_counts.items():
    print(f"{event}: {count}")