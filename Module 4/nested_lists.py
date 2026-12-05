group_scores = [
    [100, 120, 90],
    [80, 150, 110],
    [200, 95, 130],
]
print(f"Group 2 Round 3: {group_scores[1][2]}")
grand_total = 0

for idx, score_list in enumerate(group_scores):
    group_total = 0
    for score in score_list:
        group_total += score
    print(f"Group {idx + 1} total: {group_total}")
    grand_total += group_total

print(f"Grand total: {grand_total}")