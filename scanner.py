from datetime import datetime
import socket
findings = []
target = input("Enter target IP: ")
open_count = 0
start_port = int(input("Enter start port : "))
end_port = int(input("Enter end port: " ))
for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1.5)
    result = s.connect_ex((target, port))
    if result == 0:
          open_count = open_count + 1
          try:
              service = socket.getservbyport(port, "tcp")
          except OSError:
              service = "Unknown"
          try:
              banner = s.recv(1024).decode(errors="ignore").strip()
              if not banner:
                  banner = "No Banner"
          except Exception:
              banner = "No Banner"
          line = f"[+] Port {port} ({service}) : OPEN | Banner : {banner}"
          print(line)
          findings.append(line)
    s.close()
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open("scan_report.txt", "a") as f:
    f.write(f"\n--- Scan Report | Target : {target} | Time : {timestamp} ---\n")
    for item in findings:
        f.write(item + "\n")
    f.write(f"Total Open Ports: {open_count}\n")
print(f"Total Open Ports : {open_count}")


