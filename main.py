import os


LINE = "I switched to Solana because I got tired of my own payments taking longer than my builds — under a cent a move, and my rent clears before my test suite does."

if len(LINE) > 200:
    raise ValueError("Entry exceeds the 200-character limit")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
    output_file.write(LINE + "\n")

print(LINE)
print(len(LINE))
