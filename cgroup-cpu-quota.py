#!/usr/bin/env python3
"""Calculate CPU cores allowed by a Linux cgroup v2 cpu.max quota"""
import sys
quota,period = sys.argv[1:] or sys.stdin.read().split()
if int(period)<=0:
    sys.exit('Period must be positive')
if quota=='max':
    print('No local CPU quota')
elif int(quota)>0:
    print(f'{int(quota)/int(period):.4f} CPUs')
else:
    sys.exit('Expected max or a positive quota')
