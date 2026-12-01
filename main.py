import os

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pitch import PITCH as LINE, validate

if not validate(LINE):
    raise ValueError("Entry must be one line of at most 200 characters")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
    output_file.write(LINE + "\n")

print(LINE)
print(len(LINE))
