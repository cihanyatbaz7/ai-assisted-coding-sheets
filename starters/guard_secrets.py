"""Stop a prompt that contains a warehouse token before it leaves this laptop.

Claude Code runs this script every time you send a prompt. It gets the prompt
as JSON on standard input. When the script prints a "block" decision, the
prompt is not sent.
"""

import json
import re
import sys

data = json.load(sys.stdin)
prompt = data.get("prompt", "")

if re.search(r"trn_live_[A-Za-z0-9]{24}", prompt):
    print(
        json.dumps(
            {
                "decision": "block",
                "reason": "Blocked: this prompt contains a warehouse token. "
                "Remove the token and send it again.",
            }
        )
    )
