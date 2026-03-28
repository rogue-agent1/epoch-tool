#!/usr/bin/env python3
"""Unix epoch converter — human date <-> timestamp."""
import sys, time
from datetime import datetime
def cli():
    if len(sys.argv) < 2:
        now = time.time(); print(f"  Now: {int(now)}"); print(f"  ISO: {datetime.fromtimestamp(now).isoformat()}")
        return
    arg = sys.argv[1]
    if arg == "now": print(int(time.time()))
    elif arg.replace("-","").replace(":","").replace("T","").replace(" ","").isdigit() and len(arg) > 8:
        for fmt in ["%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"]:
            try: dt = datetime.strptime(arg, fmt); print(f"  Epoch: {int(dt.timestamp())}"); return
            except: pass
    else:
        ts = int(arg); dt = datetime.fromtimestamp(ts)
        print(f"  ISO: {dt.isoformat()}"); print(f"  Human: {dt.strftime('%A, %B %d, %Y %H:%M:%S')}")
        print(f"  Ago: {int(time.time()-ts)}s ({int((time.time()-ts)/86400)}d)")
if __name__ == "__main__": cli()
