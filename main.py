"""Entry program for the late-to-work excuse bounty.

The judge runs this file and reads the single sentence it writes.
The joke stacks two small betrayals: an alarm clock that snoozes
its owner, and a cat that impounds the car keys until it is
bribed with half a tuna sandwich.
"""

import os
from pathlib import Path

# One sentence, well inside the bounty's 160-character limit.
EXCUSE = (
    "My alarm clock snoozed me, my cat impounded my car keys, and "
    "the negotiation cost me twenty minutes and half a tuna sandwich."
)


def write_entry() -> Path:
    """Write the excuse where the harness expects to find it."""
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(EXCUSE + "\n", encoding="utf-8")
    return target_file


if __name__ == "__main__":
    write_entry()
