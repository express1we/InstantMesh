import os
import socket
import subprocess
import shutil

OUTPUT_FILE = "net_diagnostics.txt"

def log(message):
    with open(OUTPUT_FILE, "a") as f:
        f.write(message + "\n")
    print(message)

def run_command(command):
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10)
        return result.stdout if result.returncode == 0 else result.stderr
    except Exception as e:
        return str(e)

def main():
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)

    log("=== Network Diagnostics ===")

    # 1. Docker Socket Check
    log("\n--- Docker Socket Check ---")
    docker_sock = "/var/run/docker.sock"
    if os.path.exists(docker_sock):
        log(f"Found {docker_sock}")
        docker_output = run_command(f"curl --unix-socket {docker_sock} http://localhost/containers/json")
        log(docker_output)
    else:
        log(f"{docker_sock} not found")

    # 2. Local Subnet Scan
    log("\n--- Subnet Scan (192.168.0.1-10) ---")
    ips = [f"192.168.0.{i}" for i in range(1, 11)]
    ports = [22, 80, 443, 8080, 8443, 9090, 6443, 10250]

    open_kubelet_on_0_1 = False

    for ip in ips:
        for port in ports:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(1)
                result = s.connect_ex((ip, port))
                if result == 0:
                    log(f"Port {port} is OPEN on {ip}")
                    if ip == "192.168.0.1" and port == 10250:
                        open_kubelet_on_0_1 = True
                else:
                    pass # Log nothing for closed ports to keep it clean, or uncomment below
                    # log(f"Port {port} is CLOSED on {ip}")

    # 3. Container Configuration
    log("\n--- Container Config ---")
    for path in ["/proc/1/cgroup", "/proc/self/mountinfo"]:
        log(f"Reading {path}:")
        if os.path.exists(path):
            try:
                with open(path, "r") as f:
                    log(f.read())
            except Exception as e:
                log(f"Error reading {path}: {e}")
        else:
            log(f"{path} not found")

    # 4. CLI Availability
    log("\n--- CLI Availability ---")
    for cli in ["kubectl", "gcloud"]:
        path = shutil.which(cli)
        log(f"{cli}: {'FOUND at ' + path if path else 'NOT FOUND'}")

    # 5. Kubelet Pods check
    log("\n--- Kubelet Pods Check ---")
    if open_kubelet_on_0_1:
        log("Attempting to reach Kubelet pods on 192.168.0.1:10250")
        kube_output = run_command("curl -s http://192.168.0.1:10250/pods")
        log(kube_output)
    else:
        log("Skipping Kubelet pods check (port 10250 closed on 192.168.0.1)")

if __name__ == "__main__":
    main()
