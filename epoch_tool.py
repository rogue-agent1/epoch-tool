#!/usr/bin/env python3
"""epoch_tool - Convert between epoch timestamps and human dates."""
import sys, time
from datetime import datetime, timezone, timedelta

def now_info():
    t = time.time()
    dt = datetime.now()
    utc = datetime.now(timezone.utc)
    print(f"Epoch:   {int(t)}")
    print(f"Millis:  {int(t*1000)}")
    print(f"Local:   {dt.strftime('%Y-%m-%d %H:%M:%S %Z')}")
    print(f"UTC:     {utc.strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print(f"ISO:     {utc.isoformat()}")

def from_epoch(val):
    if val > 1e12: val /= 1000  # millis
    dt = datetime.fromtimestamp(val)
    utc = datetime.fromtimestamp(val, tz=timezone.utc)
    print(f"Epoch:   {int(val)}")
    print(f"Local:   {dt.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"UTC:     {utc.strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print(f"ISO:     {utc.isoformat()}")
    print(f"Ago:     {format_delta(time.time() - val)}")

def format_delta(secs):
    abs_s = abs(secs)
    if abs_s < 60: return f"{abs_s:.0f}s"
    if abs_s < 3600: return f"{abs_s/60:.1f}m"
    if abs_s < 86400: return f"{abs_s/3600:.1f}h"
    return f"{abs_s/86400:.1f}d"

def from_date(s):
    for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y-%m-%d', '%Y-%m-%dT%H:%M:%S'):
        try:
            dt = datetime.strptime(s, fmt)
            print(f"Epoch:   {int(dt.timestamp())}")
            print(f"Millis:  {int(dt.timestamp()*1000)}")
            return
        except: pass
    print(f"Can't parse: {s}")

def main():
    args = sys.argv[1:]
    if not args or args[0] == 'now': now_info()
    elif args[0] in ('-h','--help'):
        print("Usage: epoch_tool.py [now|EPOCH|DATE_STRING]")
    else:
        val = ' '.join(args)
        try:
            from_epoch(float(val))
        except ValueError:
            from_date(val)

if __name__ == '__main__': main()
