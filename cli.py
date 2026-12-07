#!/usr/bin/env python3
import json, sys, urllib.parse, urllib.request
q = sys.argv[1] if len(sys.argv) > 1 else "commercial building permits"
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 5
url = f"https://specstream.ai/v1/data/lists/search?q={urllib.parse.quote(q)}&limit={limit}"
with urllib.request.urlopen(url, timeout=15) as r:
    print(json.dumps(json.loads(r.read().decode()), indent=2))
