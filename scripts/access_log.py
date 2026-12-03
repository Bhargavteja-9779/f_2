"""Append one row to results/test_access_log.csv for any script that reads stored locked-test or external predictions (Deviation D16)."""
import datetime, subprocess

def log_access(task, method, reason, sets="locked_test+external_temporal"):
    c = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    ts = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    with open("results/test_access_log.csv", "a") as f:
        f.write(f'{ts},{c},{task},{method},{sets},"{reason}"\n')
