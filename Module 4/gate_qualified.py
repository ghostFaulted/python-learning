match_records = [("dmytro", 420), ("taras", 120), ("iryna", 510), ("maks", 85), ("ana", 340)]
qualified_names = []
qualified_scores = []

for name, score in match_records:
    if score >= 300:
        qualified_names.append(name)
        qualified_scores.append(score)

names_by_len = sorted(qualified_names, key=len)
top_scores = sorted(qualified_scores, reverse=True)[:2]

print(f"Qualified names: {qualified_names}")
print(f"By length: {names_by_len}")
print(f"Top 2 scores: {top_scores}")