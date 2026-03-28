import os
import subprocess

def collect_diagnostics():
    output_file = "diagnostics_output.txt"

    with open(output_file, "w") as f:
        # 1. Read /etc/hostname and /etc/os-release
        f.write("--- /etc/hostname ---\n")
        try:
            with open("/etc/hostname", "r") as h:
                f.write(h.read())
        except Exception as e:
            f.write(f"Error reading /etc/hostname: {e}\n")
        f.write("\n")

        f.write("--- /etc/os-release ---\n")
        try:
            with open("/etc/os-release", "r") as osr:
                f.write(osr.read())
        except Exception as e:
            f.write(f"Error reading /etc/os-release: {e}\n")
        f.write("\n")

        # 2. Collect all os.environ items
        f.write("--- os.environ ---\n")
        for key, value in os.environ.items():
            f.write(f"{key}={value}\n")
        f.write("\n")

        # 3. Run 'ip addr' and 'cat /etc/resolv.conf' via subprocess
        f.write("--- ip addr ---\n")
        try:
            result = subprocess.run(["ip", "addr"], capture_output=True, text=True)
            f.write(result.stdout)
            if result.stderr:
                f.write(f"Error: {result.stderr}\n")
        except Exception as e:
            f.write(f"Error running 'ip addr': {e}\n")
        f.write("\n")

        f.write("--- cat /etc/resolv.conf ---\n")
        try:
            result = subprocess.run(["cat", "/etc/resolv.conf"], capture_output=True, text=True)
            f.write(result.stdout)
            if result.stderr:
                f.write(f"Error: {result.stderr}\n")
        except Exception as e:
            f.write(f"Error running 'cat /etc/resolv.conf': {e}\n")
        f.write("\n")

if __name__ == "__main__":
    collect_diagnostics()
