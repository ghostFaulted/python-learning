group_row = ("Alpha", 24, 87.5)
group_name, member_count, avg_score = group_row
score_bounds = [50, 500]
min_score, max_score = score_bounds
print(f"Group: {group_name} | Members: {member_count} | Avg: {avg_score}")
print(f"Allowed range: {min_score} - {max_score}")