# Run as uv run python -i scripts/visits_to_url.py

import my.browser.export as b
import sys
from pprint import pprint

if len(sys.argv) < 2:
  print("Usage: uv run python -i scripts/visits_to_url.py [https://...] [multiple for OR match]")
  exit(1)

domains = sys.argv[1:]
filtered = [h for h in b.history() if any([h.url.startswith(domain) for domain in domains])]

interactive_mode = bool(getattr(sys, 'ps1', sys.flags.interactive))
if not interactive_mode:
    pprint(filtered)
    print("---")
    print("Use python -i script.py for interactive REPL")
    exit(0)
print("Entering REPL:")
print("`domains` is list[str] domains specified by you")
print("`filtered` is list[Visit] entries")
print("`pprint` is in scope for convenience")
