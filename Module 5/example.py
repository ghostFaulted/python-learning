clicks = ["home", "shop", "home", "quest", "home", "shop"]
page_counts = {}

for page in clicks:
    page_counts[page] = page_counts.get(page, 0) + 1

print([page_counts])