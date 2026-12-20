#!/usr/bin/env python3
"""Calculate CPU cores allowed by a Linux cgroup v2 cpu.max quota"""
import sys

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 cgroup-cpu-quota.py [QUOTA PERIOD]")
    print(__doc__)
    print('Pass quota and period in microseconds or redirect a cpu.max file to stdin. Ancestor quotas and cpusets can impose additional limits.')
    print('Example: python3 cgroup-cpu-quota.py 150000 100000')
    sys.exit(0)

quota,period = sys.argv[1:] or sys.stdin.read().split()
if int(period)<=0:
    sys.exit('Period must be positive')
if quota=='max':
    print('No local CPU quota')
elif int(quota)>0:
    print(f'{int(quota)/int(period):.4f} CPUs')
else:
    sys.exit('Expected max or a positive quota')
