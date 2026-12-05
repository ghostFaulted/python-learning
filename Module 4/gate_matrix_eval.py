rounds = [
    [10, 20, 30],
    [40, 50, 60]
]

rounds_total = []
for score_list in rounds:
    round_sum = 0
    for score in score_list:
        round_sum += score
    rounds_total.append(round_sum)

adjusted_round = rounds[1].copy()
adjusted_round[-1] = 100

print(f"Original rounds: {rounds}")
print(f"Round totals: {rounds_total}")
print(f"Adjusted round 2: {adjusted_round}")