"""One-sentence Moon restaurant review entry.

Writes the review to /output/entry.txt and prints it. The gate requires
UTF-8 text of 1-240 characters, not only whitespace; this text is 233.
"""

import os

TEXT = 'Two stars: no atmosphere in either sense, the service is a recorded message from 1969, and the tasting menu is dust — yet table one looks down at Earth, and no restaurant on the planet can match that view for the price of one rocket.'

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    pass
print(TEXT)
