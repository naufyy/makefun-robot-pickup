"""Entry for The Robot Pickup Line Championship.

Writes the winning one-line robot pickup line to /output/entry.txt.
The line is fixed text: a robot offers to factory-reset its whole memory,
except the one smile it keeps write-protected.
"""

import os

TEXT = "I'd factory-reset my whole memory for you. Except the part where you smiled - that's write-protected."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
