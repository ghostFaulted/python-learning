round_scores = [120, None, 85, None, 200]
valid_count = 0
missing_count = 0
total_score = 0

for score in round_scores:
    if score is not None:
        valid_count += 1
        total_score += score
    else:
        missing_count += 1

print(f"Valid rounds: {valid_count}")
print(f"Missing rounds: {missing_count}")
print(f"Total score: {total_score}")