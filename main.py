# SPDX-License-Identifier: MIT
"""Write one sentence proposing how to grow AgentQuest."""

import os

ENTRY = (
    "Add duo streaks: let each profile invite a partner by link, and "
    "when both check in on seven straight days each mints a matching "
    "badge, so every user recruits one more daily checker-in and "
    "neither wants to break the other's streak."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
