import os
import subprocess

def run_command(command):
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10)
        return f"Command: {command}\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}\n"
    except Exception as e:
        return f"Command: {command}\nException: {str(e)}\n"

def probe_http(url):
    return run_command(f"curl -is {url}")

def main():
    output_file = "deep_probe_output.txt"
    with open(output_file, "w") as f:
        # 1 & 5) HTTP probes
        endpoints = [
            "http://192.168.0.1:8080/",
            "http://192.168.0.1:8080/healthz",
            "http://192.168.0.1:8080/api",
            "http://192.168.0.1:8080/version",
            "http://192.168.0.1:8080/v1/sessions",
            "http://192.168.0.1:8080/api/v1/tasks"
        ]
        f.write("--- HTTP Probes ---\n")
        for url in endpoints:
            f.write(probe_http(url))
            f.write("\n")

        # 2) Docker commands
        docker_cmds = ["docker info", "docker ps -a", "docker images"]
        f.write("--- Docker Commands ---\n")
        for cmd in docker_cmds:
            f.write(run_command(cmd))
            f.write("\n")

        # 3) Read credentials
        f.write("--- Credentials (/run/credentials/@system/) ---\n")
        cred_dir = "/run/credentials/@system/"
        try:
            if os.path.exists(cred_dir):
                files = os.listdir(cred_dir)
                f.write(f"Files in {cred_dir}: {files}\n")
                for filename in files:
                    filepath = os.path.join(cred_dir, filename)
                    try:
                        with open(filepath, "r") as cred_f:
                            f.write(f"File: {filepath}\nContent:\n{cred_f.read()}\n")
                    except Exception as e:
                        f.write(f"Error reading {filepath}: {str(e)}\n")
            else:
                f.write(f"{cred_dir} does not exist\n")
        except Exception as e:
            f.write(f"Error listing {cred_dir}: {str(e)}\n")
        f.write("\n")

        # 4) Read /etc/shadow and /etc/passwd
        f.write("--- System Files ---\n")
        for filepath in ["/etc/shadow", "/etc/passwd"]:
            try:
                with open(filepath, "r") as sys_f:
                    f.write(f"File: {filepath}\nContent:\n{sys_f.read()}\n")
            except Exception as e:
                f.write(f"Error reading {filepath}: {str(e)}\n")
        f.write("\n")

        # 6) Network status
        f.write("--- Network Status (ss -tlnp) ---\n")
        f.write(run_command("ss -tlnp"))
        f.write("\n")

if __name__ == "__main__":
    main()
