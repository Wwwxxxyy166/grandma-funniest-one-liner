import os

# Grandma just likes the little ding.
ENTRY = """Text me when you get home. If you're already home, text me anyway, I like the little ding. Love Grandma"""
LIMIT = 120

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
