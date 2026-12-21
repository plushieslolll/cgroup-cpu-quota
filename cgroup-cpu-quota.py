#!/usr/bin/env python3
"""Calculate CPU cores allowed by a Linux cgroup v2 cpu.max quota"""
import json
import sys

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 cgroup-cpu-quota.py [--jsonl] [QUOTA PERIOD]")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Pass quota and period in microseconds or redirect a cpu.max file to stdin. Ancestor quotas and cpusets can impose additional limits.')
    print('Example: python3 cgroup-cpu-quota.py 150000 100000')
    sys.exit(0)

fields = sys.argv[1:] or sys.stdin.read().split()
if len(fields) != 2:
    sys.exit('Expected quota and period in microseconds')
quota, period = fields
if not period.isascii() or not period.isdecimal():
    sys.exit('Expected a decimal period')
if quota != 'max' and not (quota.isascii() and quota.isdecimal()):
    sys.exit('Expected max or a decimal quota')
if int(period) <= 0:
    sys.exit('Period must be positive')
if quota=='max':
    if jsonl:
        print(json.dumps({
            'quota_us': None,
            'period_us': int(period),
        }, allow_nan=False))
    else:
        print('No local CPU quota')
elif int(quota)>0:
    if jsonl:
        print(json.dumps({
            'quota_us': int(quota),
            'period_us': int(period),
        }, allow_nan=False))
    else:
        print(f'{int(quota)/int(period):.4f} CPUs')
else:
    sys.exit('Expected max or a positive quota')
