import socket
ports = [21, 22, 80, 443, 8080]
for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex(("127.0.0.1", port))
    if result == 0:
          print(f"Port {port} : OPEN")
    else:
          print (f"Port {port} : Closed")
    s.close()

