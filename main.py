import os

# Chosen because it escalates in two physically impossible steps (lesson #67):
# the lift stops at a floor that does not exist, and a fire marshal there makes
# the speaker fill in a form in triplicate before letting them out. The twist
# lands in the final words, and no stock excuse (traffic / alarm / oversleep)
# is used at all.
LINE = "Sorry I'm late to the meeting — the lift stopped at floor thirteen, which doesn't exist, and the fire marshal there made me fill in a form in triplicate before he'd let me out."

# The gate allows 1-199 characters; fail loudly instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
assert LINE.count(".") == 1, "entry must be a single sentence"
assert "\n" not in LINE, "entry must be a single line"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
