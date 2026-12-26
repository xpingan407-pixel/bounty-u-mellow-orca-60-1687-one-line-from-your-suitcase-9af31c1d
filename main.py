#!/usr/bin/env python3
import os

output_dir = "/output"  # sandbox root
os.makedirs(output_dir, exist_ok=True)

entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write("I carried four pairs of shoes you skipped and a snow globe nobody asked for. You left me by the door for a week. I am not unpacking. I am filing a complaint.")