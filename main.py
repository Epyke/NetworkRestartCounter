import subprocess as sp
import time
process = sp.Popen(["ping", "-t", "-w", "1000", "1.1.1.1"], stdout=sp.PIPE, text=True)
res = 0
outtage = False

print("Pinging started. Waiting for a network interruption...")

try:
    for line in process.stdout:
        line_lower = line.lower()
        if ("timed out" in line_lower or "unreachable" in line_lower):
            if not outtage:
                print("Network interruption detected starting to count");
                outtage = True
            res += 1

        elif("reply from" in line_lower and outtage):
            h = res // 3600
            m = (res % 3600) // 60
            s = res % 60
            print(f"Network connection restored after {h}h {m}m {s}s")

            outtage = False
            res = 0

except KeyboardInterrupt:
    process.terminate()
    print("\nProgram stopped.")