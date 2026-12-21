# cgroup-cpu-quota

Calculate CPU cores allowed by a Linux cgroup v2 cpu.max quota.

Pass quota and period in microseconds or redirect a cpu.max file to stdin. Ancestor quotas and cpusets can impose additional limits.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 cgroup-cpu-quota.py 150000 100000
```

```text
1.5000 CPUs
```

## JSON Lines

Write CPU quota and period as newline-delimited JSON for use in scripts. The default text output stays unchanged. An unlimited quota is represented by null.

```sh
python3 cgroup-cpu-quota.py --jsonl 150000 100000
```

First output record

```json
{"quota_us": 150000, "period_us": 100000}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
