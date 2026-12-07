# NET-SENTINEL v2.0

A multi-threaded Python TCP port scanner with service detection, live banner grabbing, thread-safe logging, and OPSEC-compliant reporting.

## Features
- **Multi-Threaded Engine (`ThreadPoolExecutor`)**: Scans port ranges concurrently using 50 worker threads.
- **Thread Safety (`threading.Lock`)**: Protects shared output and log structures from race conditions.
- **Service & Banner Recon**: Maps open ports via `/etc/services` and captures server banners for CVE analysis.
- **OPSEC Audit Logging**: Saves timestamped UTC scan reports to `scan_report.txt` (excluded from Git via `.gitignore`).

## Usage
Run the scanner with: `python3 scanner.py`

## Legal Disclaimer
For authorized security testing and educational use only (tested against `scanme.nmap.org`).

## Sample Output
'''text
Enter target IP: scanme.nmap.org
Enter start port : 20
Enter end port: 100
[+] Port 22 (ssh) : OPEN | Banner : SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13
[+] Port 80 (http) : OPEN | Banner : No Banner
Total Open Ports : 2
'''
