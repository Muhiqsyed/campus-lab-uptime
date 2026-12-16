# Campus Lab Uptime Notebook

AI-generated portfolio demo. Turn a fictional maintenance CSV into a ranked downtime report and spot repeated fault categories on the same piece of equipment. No network access or device monitoring.

## Run on Windows

Open PowerShell in this folder. With Python 3.9+ installed:

```powershell
py uptime.py sample.csv
py -m unittest -v
```

No third-party packages are needed. On macOS/Linux use `python3` instead of `py`.

```text
Recorded downtime
Bench-01: 75 minutes
Bench-02: 55 minutes

Repeated faults on the same equipment
Bench-01 / power supply: 2 incidents
```

Use UTF-8 CSV with exactly `equipment,fault,minutes` in the header. Each row represents one incident, with positive whole minutes. Equipment IDs are case-sensitive; fault labels are compared case-insensitively after trimming. Bad input stops the report rather than showing a partial total.

The totals sum recorded incidents; they do not calculate uptime percentages, merge overlapping incidents, or diagnose hardware. Use only fictional or sanitized equipment records.
