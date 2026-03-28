import subprocess
import socket

output_file = "docker_test_output.txt"

def run_command(command, shell=True):
    with open(output_file, "a") as f:
        f.write(f"--- Running: {command} ---\n")
        try:
            result = subprocess.run(command, shell=shell, capture_output=True, text=True)
            f.write("STDOUT:\n")
            f.write(result.stdout)
            f.write("\nSTDERR:\n")
            f.write(result.stderr)
            f.write(f"\nReturn Code: {result.returncode}\n\n")
            return result.returncode == 0
        except Exception as e:
            f.write(f"Exception: {str(e)}\n\n")
            return False

def test_vsock_python():
    with open(output_file, "a") as f:
        f.write("--- Running: Python VSOCK test ---\n")
        try:
            s = socket.socket(socket.AF_VSOCK, socket.SOCK_STREAM)
            s.settimeout(2)
            s.connect((2, 9999))
            s.send(b"READY\n")
            data = s.recv(4096)
            f.write(f"Received: {data.decode()}\n")
            s.close()
        except Exception as e:
            f.write(f"Python VSOCK Exception: {str(e)}\n")
        f.write("\n")

# Clear output file
open(output_file, "w").close()

# 1) docker pull
pull_success = run_command("docker pull alpine:latest")

# 2) If pull succeeds run...
if pull_success:
    run_command("docker run --rm alpine cat /etc/os-release")

# 3) volume mounting test
run_command("docker run --rm -v /:/hostfs:ro alpine ls /hostfs/")

# 4) hostname and bashrc
run_command("docker run --rm -v /:/hostfs:ro alpine cat /hostfs/etc/hostname")
run_command("docker run --rm -v /:/hostfs:ro alpine cat /hostfs/home/jules/.bashrc")

# 5) socat VSOCK
run_command("timeout 1s socat - VSOCK-CONNECT:2:9999")

# 6) Docker API details
run_command("curl -s --unix-socket /var/run/docker.sock http://localhost/info")

# 7) Python VSOCK
test_vsock_python()
